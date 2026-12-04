% PC Doctor — Prolog Inference Engine
% Owner: Person 2
% PLACEHOLDER — implement per team plan §6/§7.
% Custom reasoning algorithm over the rule facts in knowledge_base.pl.
% Public interface: diagnose(+Answers, -Results)
%   Answers: [answer('S01', yes|no|unknown), ...]
%   Results: [result(CauseId, CauseName, MatchedRuleIds, SupportingSymptoms, Explanation, RecommendedSolution), ...]
% sorted by cause ID; [] when nothing matches.
