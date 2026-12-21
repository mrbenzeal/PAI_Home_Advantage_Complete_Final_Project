import React from 'react';
import matches from './matches.json';
import './App.css';

type Match = {round:number; match:number; home:number; away:number; fans:boolean; split:string};
type Group = {n:number; wins:number; draws:number; losses:number};
const data: Match[] = matches;
const groups = (rows:Match[]): Group[] => [true,false].map(fans => {
  const r=rows.filter(m=>m.fans===fans);
  return {n:r.length,wins:r.filter(m=>m.home>m.away).length,draws:r.filter(m=>m.home===m.away).length,losses:r.filter(m=>m.home<m.away).length};
});
const train=groups(data.filter(m=>m.split==='train'));
const test=groups(data.filter(m=>m.split==='test'));
const all=groups(data);
const fit=train.map(g=>g.wins/g.n);
const baseline=(train[0].wins+train[1].wins)/(train[0].n+train[1].n);
const rate=(g:Group)=>g.wins/g.n;
const pct=(n:number)=>`${(100*n).toFixed(1)}%`;
const pp=(n:number)=>`${(100*n).toFixed(1)} pp`;
function score(gs:Group[],ps:number[]) {
  return gs.reduce((s,g,i)=>s+g.wins*Math.log10(ps[i])+(g.n-g.wins)*Math.log10(1-ps[i]),0);
}
const gap=(gs:Group[],ps:number[])=>gs.reduce((s,g,i)=>s+Math.abs(g.wins-g.n*ps[i]),0)/gs.reduce((s,g)=>s+g.n,0);
const diff=fit[0]-fit[1];
const se=Math.sqrt(fit.reduce((s,p,i)=>s+p*(1-p)/train[i].n,0));
const labels=['Fans present','No fans'];
function Bars({gs}:{gs:Group[]}) {
  return <div className="pai-bars" role="group" aria-label="Home wins, draws and away wins by attendance">
    {gs.map((g,i)=><div className="pai-barrow" key={labels[i]}>
      <div className="pai-barlabel"><strong>{labels[i]}</strong><strong>{pct(rate(g))} home wins</strong></div>
      <div className="pai-track" role="img" aria-label={`${labels[i]}: ${g.wins} home wins, ${g.draws} draws, ${g.losses} away wins`}>
        <span className="pai-win" style={{width:pct(g.wins/g.n)}}/><span className="pai-draw" style={{width:pct(g.draws/g.n)}}/><span className="pai-loss" style={{width:pct(g.losses/g.n)}}/>
      </div><div className="pai-small">{g.wins} wins · {g.draws} draws · {g.losses} losses · {g.n} matches</div>
    </div>)}
    <div className="pai-legend"><span><i className="pai-win"/>Home win</span><span><i className="pai-draw"/>Draw</span><span><i className="pai-loss"/>Away win</span></div>
  </div>;
}
export default class App extends React.Component<{}, {view:string; pFans:number; pEmpty:number}> {
  state={view:'all',pFans:fit[0],pEmpty:fit[1]};
  render(){
    const {view,pFans,pEmpty}=this.state;
    const gs=view==='train'?train:view==='test'?test:all;
    const guess=[pFans,pEmpty];
    return <main className="pai-home">
      <header className="pai-hero"><p className="pai-eyebrow">OBINNA ANI · PROBABILITY FOR AI · FINAL PROJECT</p><h1>Does the crowd change the game?</h1><p>Do football teams win more often at home when fans are in the stadium?</p><p>A study of Germany's 2019/20 Bundesliga.</p><div className="pai-kpis"><div><strong>{data.length}</strong><span>Real matches</span></div><div><strong>{pp(rate(all[0])-rate(all[1]))}</strong><span>Observed win-rate gap</span></div><div><strong>{test[0].n+test[1].n}</strong><span>Held-out matches</span></div></div></header>
      <section className="pai-section"><div className="pai-heading"><h2>01 / Explore the results</h2><label>Show data <select value={view} onChange={e=>this.setState({view:e.target.value})}><option value="all">All 306 matches</option><option value="train">Training only (207)</option><option value="test">Locked test set (99)</option></select></label></div><Bars gs={gs}/><p className="pai-callout">In this selection, home teams won {pp(rate(gs[0])-rate(gs[1]))} more often with fans present. A draw counts as a non-win.</p></section>
      <section className="pai-section"><h2>02 / Build a probability model</h2><p>Imagine each match as a Bernoulli trial: home win = 1; draw or away win = 0. The two parameters are the chance of a home win with fans and the chance without fans. The model assumes matches are independent within each group.</p><p>Maximum likelihood estimates each parameter using the fraction of training matches won at home. Try different parameters below; a higher score (log₁₀ likelihood) means the training data are more likely under your guess.</p>
        {labels.map((label,i)=><div className="pai-slider" key={label}><label htmlFor={`parameter-${i}`}>{label} — <strong>{pct(guess[i])}</strong></label><input id={`parameter-${i}`} type="range" min={0.01} max={0.99} step="any" value={guess[i]} onChange={e=>i===0?this.setState({pFans:Number(e.target.value)}):this.setState({pEmpty:Number(e.target.value)})}/></div>)}
        <div className="pai-score" aria-live="polite"><div> Your training score<strong>{score(train,guess).toFixed(2)}</strong></div><div>Best training score<strong>{score(train,fit).toFixed(2)}</strong></div></div><button onClick={()=>this.setState({pFans:fit[0],pEmpty:fit[1]})}>Reset to fitted parameters</button><p className="pai-small">Fitted parameters: {pct(fit[0])} with fans, {pct(fit[1])} without. These estimates remain fixed for the test below, regardless of the sliders.</p>
      </section>
      <section className="pai-section"><h2>03 / Check the locked test set</h2><p>Every third matchday (3, 6, …, 33) was assigned to the test set. The other 207 matches alone determined the parameters. The comparison model uses one training probability ({pct(baseline)}) for both groups.</p><div className="pai-scroll"><table><caption>Fixed model predictions versus held-out results</caption><thead><tr><th scope="col">Attendance</th><th scope="col">Predicted</th><th scope="col">Observed</th><th scope="col">Wins / games</th></tr></thead><tbody>{test.map((g,i)=><tr key={labels[i]}><th scope="row">{labels[i]}</th><td>{pct(fit[i])}</td><td>{pct(rate(g))}</td><td>{g.wins}/{g.n}</td></tr>)}</tbody></table></div><div className="pai-score"><div>Two-parameter test score<strong>{score(test,fit).toFixed(2)}</strong></div><div>One-parameter test score<strong>{score(test,[baseline,baseline]).toFixed(2)}</strong></div></div><p>The two-parameter model has a slightly higher test score. Its weighted average calibration gap is {pp(gap(test,fit))} (baseline: {pp(gap(test,[baseline,baseline]))}). It is somewhat overconfident in both groups because predicted win rates exceed the observed rates.</p></section>
      <section className="pai-section"><h2>04 / What can we conclude?</h2><p>Home teams won more often with fans in this season. The fitted gap is {pp(diff)}; a rough 95% Normal interval is {pp(diff-1.96*se)} to {pp(diff+1.96*se)}. It includes zero, so the evidence is suggestive rather than decisive.</p><p>Attendance was assigned by match date: before 11 March 2020 versus on or after that date. Two postponed matches from earlier rounds were played without fans. The comparison is observational; team strength, fixture difficulty, lockdown training, fatigue and repeated teams could explain part of the difference. More leagues and seasons would help.</p></section>
      <footer className="pai-footer"><strong>Data and transparency</strong><p>Data: <a href="https://openfootball.github.io/deutschland/2019-20_1-bundesliga.html">openfootball, Bundesliga 2019/20</a> (<a href="https://github.com/openfootball/deutschland/blob/master/LICENSE.md">CC0 / public domain</a>). Crowd dates: <a href="https://www.bundesliga.com/en/bundesliga/news/10-things-rhine-derby-cologne-borussia-monchengladbach-explained-weisweiler-17976">Bundesliga</a> and <a href="https://media.bundesliga-gruppe.de/sites/3/2021/03/EN_DFL_Wirtschaftsreport_2021_M.pdf">DFL Economic Report 2021, p. 9</a>. Scores transcribed from the published results; no simulated match data. ChatGPT assisted with analysis, code and writeup. The test partition was excluded from fitting; AI could see the published results during transcription.</p></footer>
    </main>;
  }
}
