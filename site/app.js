"use strict";
const rows = [
["Random Forest",.9856,.9864,.9882,.9966],["Decision Tree",.9856,.9853,.9882,.9881],["HistGradientBoosting",.9856,.9857,.9882,.9940],["Extra Trees",.9128,.9097,.9282,.9722],["Logistic Regression",.7968,.7860,.8339,.8811],["SVM",.7346,.7175,.7854,.8208],["Gaussian NB",.6846,.7421,.6517,.8641],["KNN",.6482,.6369,.7052,.6931],["Dummy baseline",.6141,.5000,.7609,.5000]
];
const indices = {accuracy:1, balanced:2, f1:3, auc:4};
const select = document.getElementById("metric");
const bars = document.getElementById("bars");
function draw(){
 const k=indices[select.value] || 1;
 const sorted=rows.slice().sort((a,b)=>b[k]-a[k]);
 const fragment=document.createDocumentFragment();
 for(const row of sorted){
  const item=document.createElement("div");item.className="bar-row";
  const name=document.createElement("span");name.textContent=row[0];
  const track=document.createElement("div");track.className="track";track.setAttribute("aria-hidden","true");
  const fill=document.createElement("div");fill.className="fill";fill.style.width=(row[k]*100)+"%";track.append(fill);
  const value=document.createElement("span");value.className="value";value.textContent=k<=2?(row[k]*100).toFixed(2)+"%":row[k].toFixed(4);
  item.append(name,track,value);fragment.append(item);
 }
 bars.replaceChildren(fragment);
}
select.addEventListener("change",draw);draw();
