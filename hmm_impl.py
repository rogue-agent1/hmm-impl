#!/usr/bin/env python3
"""hmm_impl - Hidden Markov Model with Viterbi decoding."""
import sys, math
class HMM:
    def __init__(self, states, obs, start_p, trans_p, emit_p):
        self.states=states; self.obs=obs
        self.start=start_p; self.trans=trans_p; self.emit=emit_p
    def viterbi(self, observations):
        V = [{}]; path = {}
        for s in self.states:
            V[0][s] = self.start[s] * self.emit[s].get(observations[0], 1e-10)
            path[s] = [s]
        for t in range(1, len(observations)):
            V.append({}); new_path = {}
            for s in self.states:
                prob, prev = max((V[t-1][s0]*self.trans[s0][s]*self.emit[s].get(observations[t],1e-10), s0) for s0 in self.states)
                V[t][s] = prob; new_path[s] = path[prev] + [s]
            path = new_path
        prob, state = max((V[-1][s], s) for s in self.states)
        return path[state], prob
    def forward(self, observations):
        fwd = [{s: self.start[s]*self.emit[s].get(observations[0],1e-10) for s in self.states}]
        for t in range(1, len(observations)):
            fwd.append({s: sum(fwd[t-1][s0]*self.trans[s0][s] for s0 in self.states)*self.emit[s].get(observations[t],1e-10) for s in self.states})
        return sum(fwd[-1].values())
if __name__=="__main__":
    states = ["Rainy","Sunny"]
    hmm = HMM(states, ["walk","shop","clean"],
        {"Rainy":0.6,"Sunny":0.4},
        {"Rainy":{"Rainy":0.7,"Sunny":0.3},"Sunny":{"Rainy":0.4,"Sunny":0.6}},
        {"Rainy":{"walk":0.1,"shop":0.4,"clean":0.5},"Sunny":{"walk":0.6,"shop":0.3,"clean":0.1}})
    obs = ["walk","shop","clean"]
    path, prob = hmm.viterbi(obs)
    print(f"Observations: {obs}"); print(f"Most likely: {path} (p={prob:.6f})")
    print(f"Total probability: {hmm.forward(obs):.6f}")
