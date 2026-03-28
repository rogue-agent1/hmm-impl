#!/usr/bin/env python3
"""Hidden Markov Model with Viterbi and forward-backward."""
import math
class HMM:
    def __init__(self,states,observations,start_prob,trans_prob,emit_prob):
        self.states=states;self.obs=observations
        self.start=start_prob;self.trans=trans_prob;self.emit=emit_prob
    def viterbi(self,observations):
        V=[{}];path={}
        for s in self.states:
            V[0][s]=self.start[s]*self.emit[s].get(observations[0],1e-10)
            path[s]=[s]
        for t in range(1,len(observations)):
            V.append({});new_path={}
            for s in self.states:
                prob,prev=max((V[t-1][ps]*self.trans[ps][s]*self.emit[s].get(observations[t],1e-10),ps) for ps in self.states)
                V[t][s]=prob;new_path[s]=path[prev]+[s]
            path=new_path
        prob,state=max((V[-1][s],s) for s in self.states)
        return path[state],prob
    def forward(self,observations):
        alpha=[{s:self.start[s]*self.emit[s].get(observations[0],1e-10) for s in self.states}]
        for t in range(1,len(observations)):
            alpha.append({})
            for s in self.states:
                alpha[t][s]=sum(alpha[t-1][ps]*self.trans[ps][s] for ps in self.states)*self.emit[s].get(observations[t],1e-10)
        return sum(alpha[-1].values())
if __name__=="__main__":
    states=["Sunny","Rainy"]
    hmm=HMM(states,["Walk","Shop","Clean"],
        {"Sunny":0.6,"Rainy":0.4},
        {"Sunny":{"Sunny":0.7,"Rainy":0.3},"Rainy":{"Sunny":0.4,"Rainy":0.6}},
        {"Sunny":{"Walk":0.6,"Shop":0.3,"Clean":0.1},"Rainy":{"Walk":0.1,"Shop":0.4,"Clean":0.5}})
    path,prob=hmm.viterbi(["Walk","Shop","Clean","Walk"])
    print(f"Viterbi: {path}, prob={prob:.6f}")
    fwd=hmm.forward(["Walk","Shop","Clean"])
    print(f"Forward prob: {fwd:.6f}")
    print("HMM OK")
