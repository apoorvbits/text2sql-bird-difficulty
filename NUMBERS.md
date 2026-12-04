# NUMBERS ledger

Every number in the paper is a LaTeX macro generated from a result file. Regenerate with `python analysis.py && python make_numbers.py`.

| macro | value | what | file | command |
|---|---|---|---|---|
| `\AccQwenThreebSimple` | 49.0 | qwen3b simple: 98/200 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebSimpleLo` | 42.2 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebSimpleHi` | 55.9 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenThreebSimple` | 98/200 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebModerate` | 28.1 | qwen3b moderate: 56/199 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebModerateLo` | 22.4 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebModerateHi` | 34.8 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenThreebModerate` | 56/199 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebChallenging` | 24.3 | qwen3b challenging: 35/144 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebChallengingLo` | 18.0 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenThreebChallengingHi` | 31.9 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenThreebChallenging` | 35/144 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbSimple` | 58.0 | qwen7b simple: 116/200 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbSimpleLo` | 51.1 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbSimpleHi` | 64.6 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenSevenbSimple` | 116/200 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbModerate` | 35.7 | qwen7b moderate: 71/199 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbModerateLo` | 29.4 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbModerateHi` | 42.5 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenSevenbModerate` | 71/199 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbChallenging` | 31.9 | qwen7b challenging: 46/144 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbChallengingLo` | 24.9 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenSevenbChallengingHi` | 39.9 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenSevenbChallenging` | 46/144 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbSimple` | 66.0 | qwen14b simple: 132/200 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbSimpleLo` | 59.2 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbSimpleHi` | 72.2 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenOneFourbSimple` | 132/200 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbModerate` | 46.7 | qwen14b moderate: 93/199 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbModerateLo` | 39.9 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbModerateHi` | 53.7 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenOneFourbModerate` | 93/199 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbChallenging` | 43.8 | qwen14b challenging: 63/144 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbChallengingLo` | 35.9 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccQwenOneFourbChallengingHi` | 51.9 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KQwenOneFourbChallenging` | 63/144 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbSimple` | 48.5 | llama8b simple: 97/200 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbSimpleLo` | 41.7 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbSimpleHi` | 55.4 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KLlamaEightbSimple` | 97/200 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbModerate` | 24.1 | llama8b moderate: 48/199 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbModerateLo` | 18.7 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbModerateHi` | 30.5 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KLlamaEightbModerate` | 48/199 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbChallenging` | 19.4 | llama8b challenging: 28/144 | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbChallengingLo` | 13.8 | Wilson 95% lower | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\AccLlamaEightbChallengingHi` | 26.7 | Wilson 95% upper | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\KLlamaEightbChallenging` | 28/144 | correct/total | out/table1_accuracy_by_difficulty.csv | `python analysis.py` |
| `\WaccQwenThreeb` | 40.4 | re-weighted overall | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenThreebLo` | 36.0 | bootstrap 2.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenThreebHi` | 44.9 | bootstrap 97.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenSevenb` | 48.8 | re-weighted overall | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenSevenbLo` | 44.4 | bootstrap 2.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenSevenbHi` | 53.5 | bootstrap 97.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenOneFourb` | 58.1 | re-weighted overall | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenOneFourbLo` | 53.5 | bootstrap 2.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccQwenOneFourbHi` | 62.7 | bootstrap 97.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccLlamaEightb` | 38.4 | re-weighted overall | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccLlamaEightbLo` | 33.7 | bootstrap 2.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\WaccLlamaEightbHi` | 43.2 | bootstrap 97.5% | out/table1b_weighted_overall.csv | `python analysis.py` |
| `\GapQwenThreebSimpleModerate` | 20.9 | pp drop simple - moderate | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebSimpleModerateLo` | 11.8 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebSimpleModerateHi` | 30.4 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebModerateChallenging` | 3.8 | pp drop moderate - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebModerateChallengingLo` | -5.7 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebModerateChallengingHi` | 13.0 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebSimpleChallenging` | 24.7 | pp drop simple - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebSimpleChallengingLo` | 14.9 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenThreebSimpleChallengingHi` | 34.8 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbSimpleModerate` | 22.3 | pp drop simple - moderate | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbSimpleModerateLo` | 12.3 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbSimpleModerateHi` | 31.8 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbModerateChallenging` | 3.7 | pp drop moderate - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbModerateChallengingLo` | -6.3 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbModerateChallengingHi` | 13.8 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbSimpleChallenging` | 26.1 | pp drop simple - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbSimpleChallengingLo` | 15.7 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenSevenbSimpleChallengingHi` | 36.7 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbSimpleModerate` | 19.3 | pp drop simple - moderate | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbSimpleModerateLo` | 9.7 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbSimpleModerateHi` | 28.8 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbModerateChallenging` | 3.0 | pp drop moderate - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbModerateChallengingLo` | -7.6 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbModerateChallengingHi` | 13.6 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbSimpleChallenging` | 22.3 | pp drop simple - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbSimpleChallengingLo` | 11.6 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapQwenOneFourbSimpleChallengingHi` | 32.9 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbSimpleModerate` | 24.4 | pp drop simple - moderate | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbSimpleModerateLo` | 15.4 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbSimpleModerateHi` | 33.9 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbModerateChallenging` | 4.7 | pp drop moderate - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbModerateChallengingLo` | -3.7 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbModerateChallengingHi` | 13.5 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbSimpleChallenging` | 29.1 | pp drop simple - challenging | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbSimpleChallengingLo` | 19.7 | bootstrap lo | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\GapLlamaEightbSimpleChallengingHi` | 38.2 | bootstrap hi | out/table1c_difficulty_gaps.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbAllPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbAllOnlya` | 39 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbAllOnlyb` | 83 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbAllPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbAllOnlya` | 22 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbAllOnlyb` | 121 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbAllPholm` | 0.174 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbAllOnlya` | 69 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbAllOnlyb` | 53 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbAllPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbAllOnlya` | 20 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbAllOnlyb` | 75 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbAllPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbAllOnlya` | 93 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbAllOnlyb` | 33 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbAllPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbAllOnlya` | 131 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbAllOnlyb` | 16 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbSimplePholm` | 0.077 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbSimpleOnlya` | 14 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbSimpleOnlyb` | 32 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbSimplePholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbSimpleOnlya` | 6 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbSimpleOnlyb` | 40 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbSimplePholm` | 1.000 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbSimpleOnlya` | 22 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbSimpleOnlyb` | 21 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbSimplePholm` | 0.056 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbSimpleOnlya` | 8 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbSimpleOnlyb` | 24 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbSimplePholm` | 0.077 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbSimpleOnlya` | 35 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbSimpleOnlyb` | 16 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbSimplePholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbSimpleOnlya` | 40 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbSimpleOnlyb` | 5 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbModeratePholm` | 0.178 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbModerateOnlya` | 15 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbModerateOnlyb` | 30 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbModeratePholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbModerateOnlya` | 11 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbModerateOnlyb` | 48 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbModeratePholm` | 0.795 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbModerateOnlya` | 29 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbModerateOnlyb` | 21 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbModeratePholm` | 0.002 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbModerateOnlya` | 6 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbModerateOnlyb` | 28 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbModeratePholm` | 0.003 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbModerateOnlya` | 31 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbModerateOnlyb` | 8 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbModeratePholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbModerateOnlya` | 50 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbModerateOnlyb` | 5 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbChallengingPholm` | 0.283 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbChallengingOnlya` | 10 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenSevenbChallengingOnlyb` | 21 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbChallengingPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbChallengingOnlya` | 5 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebQwenOneFourbChallengingOnlyb` | 33 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbChallengingPholm` | 0.795 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbChallengingOnlya` | 18 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenThreebLlamaEightbChallengingOnlyb` | 11 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbChallengingPholm` | 0.023 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbChallengingOnlya` | 6 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbQwenOneFourbChallengingOnlyb` | 23 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbChallengingPholm` | 0.035 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbChallengingOnlya` | 27 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenSevenbLlamaEightbChallengingOnlyb` | 9 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbChallengingPholm` | <0.001 | Holm-corrected exact McNemar p | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbChallengingOnlya` | 41 | only model a correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\McnQwenOneFourbLlamaEightbChallengingOnlyb` | 6 | only model b correct | out/table2_pairwise_mcnemar.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimple` | 9.0 | qwen3b->qwen7b gain on simple | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleLo` | 3.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleHi` | 16.0 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainModerate` | 7.5 | qwen3b->qwen7b gain on moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainModerateLo` | 1.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainModerateHi` | 14.6 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainChallenging` | 7.6 | qwen3b->qwen7b gain on challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainChallengingLo` | 0.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainChallengingHi` | 15.3 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainModerateVsChallenging` | -0.1 | qwen3b->qwen7b gain moderate minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainModerateVsChallengingLo` | -10.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainModerateVsChallengingHi` | 9.7 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleVsChallenging` | 1.4 | qwen3b->qwen7b gain simple minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleVsChallengingLo` | -8.2 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleVsChallengingHi` | 11.6 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleVsModerate` | 1.5 | qwen3b->qwen7b gain simple minus gain moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleVsModerateLo` | -7.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenSevenbGainSimpleVsModerateHi` | 11.0 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimple` | 17.0 | qwen3b->qwen14b gain on simple | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleLo` | 11.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleHi` | 23.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainModerate` | 18.6 | qwen3b->qwen14b gain on moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainModerateLo` | 11.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainModerateHi` | 26.1 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainChallenging` | 19.4 | qwen3b->qwen14b gain on challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainChallengingLo` | 11.8 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainChallengingHi` | 27.1 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainModerateVsChallenging` | -0.9 | qwen3b->qwen14b gain moderate minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainModerateVsChallengingLo` | -11.2 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainModerateVsChallengingHi` | 10.6 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleVsChallenging` | -2.4 | qwen3b->qwen14b gain simple minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleVsChallengingLo` | -12.3 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleVsChallengingHi` | 7.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleVsModerate` | -1.6 | qwen3b->qwen14b gain simple minus gain moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleVsModerateLo` | -10.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebQwenOneFourbGainSimpleVsModerateHi` | 7.9 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimple` | -0.5 | qwen3b->llama8b gain on simple | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleLo` | -6.5 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleHi` | 6.0 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainModerate` | -4.0 | qwen3b->llama8b gain on moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainModerateLo` | -10.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainModerateHi` | 3.0 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainChallenging` | -4.9 | qwen3b->llama8b gain on challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainChallengingLo` | -11.8 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainChallengingHi` | 2.1 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainModerateVsChallenging` | 0.8 | qwen3b->llama8b gain moderate minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainModerateVsChallengingLo` | -8.9 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainModerateVsChallengingHi` | 11.2 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleVsChallenging` | 4.4 | qwen3b->llama8b gain simple minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleVsChallengingLo` | -5.2 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleVsChallengingHi` | 14.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleVsModerate` | 3.5 | qwen3b->llama8b gain simple minus gain moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleVsModerateLo` | -5.5 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenThreebLlamaEightbGainSimpleVsModerateHi` | 13.0 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimple` | 8.0 | qwen7b->qwen14b gain on simple | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleLo` | 2.5 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleHi` | 13.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainModerate` | 11.1 | qwen7b->qwen14b gain on moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainModerateLo` | 6.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainModerateHi` | 16.6 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainChallenging` | 11.8 | qwen7b->qwen14b gain on challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainChallengingLo` | 4.9 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainChallengingHi` | 18.8 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainModerateVsChallenging` | -0.8 | qwen7b->qwen14b gain moderate minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainModerateVsChallengingLo` | -9.7 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainModerateVsChallengingHi` | 8.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleVsChallenging` | -3.8 | qwen7b->qwen14b gain simple minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleVsChallengingLo` | -13.1 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleVsChallengingHi` | 5.2 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleVsModerate` | -3.1 | qwen7b->qwen14b gain simple minus gain moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleVsModerateLo` | -11.1 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbQwenOneFourbGainSimpleVsModerateHi` | 4.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimple` | -9.5 | qwen7b->llama8b gain on simple | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleLo` | -16.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleHi` | -2.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainModerate` | -11.6 | qwen7b->llama8b gain on moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainModerateLo` | -17.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainModerateHi` | -5.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainChallenging` | -12.5 | qwen7b->llama8b gain on challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainChallengingLo` | -20.1 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainChallengingHi` | -4.9 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainModerateVsChallenging` | 0.9 | qwen7b->llama8b gain moderate minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainModerateVsChallengingLo` | -8.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainModerateVsChallengingHi` | 10.7 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleVsChallenging` | 3.0 | qwen7b->llama8b gain simple minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleVsChallengingLo` | -7.2 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleVsChallengingHi` | 13.3 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleVsModerate` | 2.1 | qwen7b->llama8b gain simple minus gain moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleVsModerateLo` | -7.0 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenSevenbLlamaEightbGainSimpleVsModerateHi` | 11.1 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimple` | -17.5 | qwen14b->llama8b gain on simple | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleLo` | -23.5 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleHi` | -11.5 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainModerate` | -22.6 | qwen14b->llama8b gain on moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainModerateLo` | -29.1 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainModerateHi` | -16.1 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainChallenging` | -24.3 | qwen14b->llama8b gain on challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainChallengingLo` | -32.6 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainChallengingHi` | -16.0 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainModerateVsChallenging` | 1.7 | qwen14b->llama8b gain moderate minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainModerateVsChallengingLo` | -8.9 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainModerateVsChallengingHi` | 12.3 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleVsChallenging` | 6.8 | qwen14b->llama8b gain simple minus gain challenging | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleVsChallengingLo` | -3.4 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleVsChallengingHi` | 17.3 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleVsModerate` | 5.1 | qwen14b->llama8b gain simple minus gain moderate | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleVsModerateLo` | -4.4 | paired bootstrap lo | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\GnQwenOneFourbLlamaEightbGainSimpleVsModerateHi` | 14.1 | paired bootstrap hi | out/table2c_gain_by_difficulty.csv | `python analysis.py` |
| `\WaldQwenThreebFeatGivenLabel` | <0.001 | structural features | label | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenThreebLabelGivenFeat` | 0.324 | label | structural features | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenThreebFeatGivenLabelLR` | <0.001 | structural features | label (naive LR, ignores clustering) | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenSevenbFeatGivenLabel` | <0.001 | structural features | label | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenSevenbLabelGivenFeat` | 0.329 | label | structural features | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenSevenbFeatGivenLabelLR` | <0.001 | structural features | label (naive LR, ignores clustering) | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenOneFourbFeatGivenLabel` | 0.013 | structural features | label | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenOneFourbLabelGivenFeat` | 0.065 | label | structural features | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldQwenOneFourbFeatGivenLabelLR` | <0.001 | structural features | label (naive LR, ignores clustering) | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldLlamaEightbFeatGivenLabel` | 0.004 | structural features | label | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldLlamaEightbLabelGivenFeat` | 0.338 | label | structural features | out/table3c_block_tests.csv | `python analysis.py` |
| `\WaldLlamaEightbFeatGivenLabelLR` | <0.001 | structural features | label (naive LR, ignores clustering) | out/table3c_block_tests.csv | `python analysis.py` |
| `\OrOneQwenThreebNjoins` | 0.83 | odds ratio per SD, n_joins | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNjoinsLo` | 0.60 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNjoinsHi` | 1.14 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNjoinsP` | 0.243 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNesting` | 1.07 | odds ratio per SD, nesting | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNestingLo` | 0.90 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNestingHi` | 1.27 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNestingP` | 0.463 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNagg` | 0.70 | odds ratio per SD, n_agg | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNaggLo` | 0.52 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNaggHi` | 0.94 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNaggP` | 0.018 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebHasgroup` | 0.76 | odds ratio per SD, has_group | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebHasgroupLo` | 0.59 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebHasgroupHi` | 0.99 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebHasgroupP` | 0.039 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNcomparisons` | 0.63 | odds ratio per SD, n_comparisons | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNcomparisonsLo` | 0.47 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNcomparisonsHi` | 0.85 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebNcomparisonsP` | 0.002 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebSqllentok` | 0.35 | odds ratio per SD, sql_len_tok | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebSqllentokLo` | 0.22 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebSqllentokHi` | 0.55 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenThreebSqllentokP` | <0.001 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNjoins` | 0.79 | odds ratio per SD, n_joins | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNjoinsLo` | 0.54 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNjoinsHi` | 1.14 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNjoinsP` | 0.203 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNesting` | 0.94 | odds ratio per SD, nesting | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNestingLo` | 0.74 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNestingHi` | 1.20 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNestingP` | 0.618 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNagg` | 0.85 | odds ratio per SD, n_agg | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNaggLo` | 0.70 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNaggHi` | 1.03 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNaggP` | 0.088 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbHasgroup` | 0.79 | odds ratio per SD, has_group | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbHasgroupLo` | 0.67 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbHasgroupHi` | 0.93 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbHasgroupP` | 0.004 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNcomparisons` | 0.68 | odds ratio per SD, n_comparisons | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNcomparisonsLo` | 0.49 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNcomparisonsHi` | 0.92 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbNcomparisonsP` | 0.014 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbSqllentok` | 0.37 | odds ratio per SD, sql_len_tok | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbSqllentokLo` | 0.20 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbSqllentokHi` | 0.70 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenSevenbSqllentokP` | 0.002 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNjoins` | 0.79 | odds ratio per SD, n_joins | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNjoinsLo` | 0.55 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNjoinsHi` | 1.13 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNjoinsP` | 0.197 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNesting` | 0.95 | odds ratio per SD, nesting | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNestingLo` | 0.77 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNestingHi` | 1.17 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNestingP` | 0.599 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNagg` | 0.74 | odds ratio per SD, n_agg | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNaggLo` | 0.58 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNaggHi` | 0.94 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNaggP` | 0.012 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbHasgroup` | 0.85 | odds ratio per SD, has_group | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbHasgroupLo` | 0.74 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbHasgroupHi` | 0.98 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbHasgroupP` | 0.021 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNcomparisons` | 0.64 | odds ratio per SD, n_comparisons | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNcomparisonsLo` | 0.47 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNcomparisonsHi` | 0.88 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbNcomparisonsP` | 0.006 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbSqllentok` | 0.40 | odds ratio per SD, sql_len_tok | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbSqllentokLo` | 0.21 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbSqllentokHi` | 0.76 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneQwenOneFourbSqllentokP` | 0.005 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNjoins` | 0.81 | odds ratio per SD, n_joins | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNjoinsLo` | 0.55 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNjoinsHi` | 1.18 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNjoinsP` | 0.273 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNesting` | 0.91 | odds ratio per SD, nesting | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNestingLo` | 0.67 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNestingHi` | 1.24 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNestingP` | 0.553 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNagg` | 0.77 | odds ratio per SD, n_agg | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNaggLo` | 0.52 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNaggHi` | 1.15 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNaggP` | 0.203 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbHasgroup` | 0.70 | odds ratio per SD, has_group | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbHasgroupLo` | 0.47 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbHasgroupHi` | 1.06 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbHasgroupP` | 0.094 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNcomparisons` | 0.77 | odds ratio per SD, n_comparisons | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNcomparisonsLo` | 0.55 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNcomparisonsHi` | 1.07 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbNcomparisonsP` | 0.123 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbSqllentok` | 0.39 | odds ratio per SD, sql_len_tok | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbSqllentokLo` | 0.21 | 95% lo | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbSqllentokHi` | 0.72 | 95% hi | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrOneLlamaEightbSqllentokP` | 0.003 | p (db-clustered) | out/table3d_single_feature_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNjoins` | 2.00 | odds ratio per SD, n_joins | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNjoinsLo` | 1.37 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNjoinsHi` | 2.92 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNjoinsP` | <0.001 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNesting` | 1.75 | odds ratio per SD, nesting | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNestingLo` | 1.45 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNestingHi` | 2.10 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNestingP` | <0.001 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNagg` | 1.07 | odds ratio per SD, n_agg | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNaggLo` | 0.70 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNaggHi` | 1.65 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNaggP` | 0.754 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebHasgroup` | 0.82 | odds ratio per SD, has_group | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebHasgroupLo` | 0.62 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebHasgroupHi` | 1.07 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebHasgroupP` | 0.146 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNcomparisons` | 1.14 | odds ratio per SD, n_comparisons | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNcomparisonsLo` | 0.89 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNcomparisonsHi` | 1.45 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebNcomparisonsP` | 0.293 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebSqllentok` | 0.10 | odds ratio per SD, sql_len_tok | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebSqllentokLo` | 0.06 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebSqllentokHi` | 0.16 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebSqllentokP` | <0.001 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelmoderate` | 0.88 | odds ratio per SD, label_moderate | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelmoderateLo` | 0.53 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelmoderateHi` | 1.47 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelmoderateP` | 0.635 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelchallenging` | 1.25 | odds ratio per SD, label_challenging | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelchallengingLo` | 0.74 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelchallengingHi` | 2.10 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenThreebLabelchallengingP` | 0.405 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNjoins` | 1.56 | odds ratio per SD, n_joins | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNjoinsLo` | 1.17 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNjoinsHi` | 2.10 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNjoinsP` | 0.003 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNesting` | 1.33 | odds ratio per SD, nesting | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNestingLo` | 1.08 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNestingHi` | 1.64 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNestingP` | 0.006 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNagg` | 1.31 | odds ratio per SD, n_agg | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNaggLo` | 0.99 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNaggHi` | 1.73 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNaggP` | 0.057 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbHasgroup` | 0.84 | odds ratio per SD, has_group | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbHasgroupLo` | 0.71 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbHasgroupHi` | 1.00 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbHasgroupP` | 0.052 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNcomparisons` | 1.23 | odds ratio per SD, n_comparisons | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNcomparisonsLo` | 0.95 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNcomparisonsHi` | 1.60 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbNcomparisonsP` | 0.122 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbSqllentok` | 0.15 | odds ratio per SD, sql_len_tok | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbSqllentokLo` | 0.08 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbSqllentokHi` | 0.26 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbSqllentokP` | <0.001 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelmoderate` | 0.76 | odds ratio per SD, label_moderate | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelmoderateLo` | 0.45 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelmoderateHi` | 1.28 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelmoderateP` | 0.297 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelchallenging` | 1.06 | odds ratio per SD, label_challenging | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelchallengingLo` | 0.44 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelchallengingHi` | 2.58 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenSevenbLabelchallengingP` | 0.892 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNjoins` | 1.30 | odds ratio per SD, n_joins | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNjoinsLo` | 0.88 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNjoinsHi` | 1.94 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNjoinsP` | 0.190 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNesting` | 1.30 | odds ratio per SD, nesting | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNestingLo` | 1.06 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNestingHi` | 1.59 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNestingP` | 0.012 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNagg` | 0.98 | odds ratio per SD, n_agg | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNaggLo` | 0.75 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNaggHi` | 1.29 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNaggP` | 0.883 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbHasgroup` | 0.91 | odds ratio per SD, has_group | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbHasgroupLo` | 0.77 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbHasgroupHi` | 1.07 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbHasgroupP` | 0.243 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNcomparisons` | 1.02 | odds ratio per SD, n_comparisons | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNcomparisonsLo` | 0.67 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNcomparisonsHi` | 1.55 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbNcomparisonsP` | 0.926 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbSqllentok` | 0.27 | odds ratio per SD, sql_len_tok | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbSqllentokLo` | 0.11 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbSqllentokHi` | 0.68 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbSqllentokP` | 0.006 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelmoderate` | 0.79 | odds ratio per SD, label_moderate | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelmoderateLo` | 0.42 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelmoderateHi` | 1.48 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelmoderateP` | 0.470 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelchallenging` | 1.25 | odds ratio per SD, label_challenging | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelchallengingLo` | 0.50 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelchallengingHi` | 3.12 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiQwenOneFourbLabelchallengingP` | 0.634 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNjoins` | 1.44 | odds ratio per SD, n_joins | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNjoinsLo` | 0.90 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNjoinsHi` | 2.31 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNjoinsP` | 0.128 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNesting` | 1.23 | odds ratio per SD, nesting | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNestingLo` | 0.90 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNestingHi` | 1.67 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNestingP` | 0.188 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNagg` | 1.12 | odds ratio per SD, n_agg | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNaggLo` | 0.74 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNaggHi` | 1.68 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNaggP` | 0.597 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbHasgroup` | 0.81 | odds ratio per SD, has_group | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbHasgroupLo` | 0.52 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbHasgroupHi` | 1.27 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbHasgroupP` | 0.360 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNcomparisons` | 1.54 | odds ratio per SD, n_comparisons | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNcomparisonsLo` | 0.99 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNcomparisonsHi` | 2.42 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbNcomparisonsP` | 0.058 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbSqllentok` | 0.15 | odds ratio per SD, sql_len_tok | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbSqllentokLo` | 0.05 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbSqllentokHi` | 0.45 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbSqllentokP` | <0.001 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelmoderate` | 0.60 | odds ratio per SD, label_moderate | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelmoderateLo` | 0.30 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelmoderateHi` | 1.20 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelmoderateP` | 0.147 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelchallenging` | 0.69 | odds ratio per SD, label_challenging | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelchallengingLo` | 0.34 | 95% lo | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelchallengingHi` | 1.39 | 95% hi | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\OrMultiLlamaEightbLabelchallengingP` | 0.297 | p (db-clustered) | out/table3b_logit_features_plus_label.csv | `python analysis.py` |
| `\AucQwenThreebLabelonly` | 0.538 | grouped CV AUC, label only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenThreebFeaturesonly` | 0.682 | grouped CV AUC, features only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenThreebLabelplusfeatures` | 0.678 | grouped CV AUC, label + features | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenThreebExploratoryfeaturesplustextlength` | 0.697 | grouped CV AUC, exploratory: features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenThreebExploratorylabelplusfeaturesplustextlength` | 0.689 | grouped CV AUC, exploratory: label + features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenSevenbLabelonly` | 0.542 | grouped CV AUC, label only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenSevenbFeaturesonly` | 0.655 | grouped CV AUC, features only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenSevenbLabelplusfeatures` | 0.644 | grouped CV AUC, label + features | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenSevenbExploratoryfeaturesplustextlength` | 0.680 | grouped CV AUC, exploratory: features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenSevenbExploratorylabelplusfeaturesplustextlength` | 0.668 | grouped CV AUC, exploratory: label + features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenOneFourbLabelonly` | 0.536 | grouped CV AUC, label only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenOneFourbFeaturesonly` | 0.639 | grouped CV AUC, features only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenOneFourbLabelplusfeatures` | 0.631 | grouped CV AUC, label + features | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenOneFourbExploratoryfeaturesplustextlength` | 0.653 | grouped CV AUC, exploratory: features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucQwenOneFourbExploratorylabelplusfeaturesplustextlength` | 0.645 | grouped CV AUC, exploratory: label + features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucLlamaEightbLabelonly` | 0.574 | grouped CV AUC, label only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucLlamaEightbFeaturesonly` | 0.678 | grouped CV AUC, features only | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucLlamaEightbLabelplusfeatures` | 0.668 | grouped CV AUC, label + features | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucLlamaEightbExploratoryfeaturesplustextlength` | 0.694 | grouped CV AUC, exploratory: features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\AucLlamaEightbExploratorylabelplusfeaturesplustextlength` | 0.682 | grouped CV AUC, exploratory: label + features + text length | out/table4_label_vs_features_auc.csv | `python analysis.py` |
| `\LpZero` | 0.818 | macro one-vs-rest AUC (label from 6 features) | out/table6b_label_predictability.csv | `python analysis.py` |
| `\LpOne` | 0.726 | accuracy (label from 6 features) | out/table6b_label_predictability.csv | `python analysis.py` |
| `\LpTwo` | 0.603 | majority-class accuracy | out/table6b_label_predictability.csv | `python analysis.py` |
| `\LpThree` | 0.802 | AUC challenging vs rest | out/table6b_label_predictability.csv | `python analysis.py` |
| `\LpFour` | 0.858 | AUC simple vs rest | out/table6b_label_predictability.csv | `python analysis.py` |
| `\LpFive` | 1534 | n questions (parsed) | out/table6b_label_predictability.csv | `python analysis.py` |
| `\LpSix` | 5 | CV folds (grouped by database) | out/table6b_label_predictability.csv | `python analysis.py` |
| `\RhoNjoins` | 0.33 | Spearman rho label vs n_joins (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNjoinsSimple` | 0.75 | mean n_joins for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNjoinsModerate` | 1.16 | mean n_joins for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNjoinsChallenging` | 1.35 | mean n_joins for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoNesting` | 0.13 | Spearman rho label vs nesting (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNestingSimple` | 0.06 | mean nesting for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNestingModerate` | 0.09 | mean nesting for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNestingChallenging` | 0.23 | mean nesting for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoNagg` | 0.22 | Spearman rho label vs n_agg (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNaggSimple` | 0.42 | mean n_agg for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNaggModerate` | 0.70 | mean n_agg for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNaggChallenging` | 1.29 | mean n_agg for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoHasgroup` | 0.13 | Spearman rho label vs has_group (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHasgroupSimple` | 0.05 | mean has_group for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHasgroupModerate` | 0.12 | mean has_group for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHasgroupChallenging` | 0.13 | mean has_group for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoNcomparisons` | 0.49 | Spearman rho label vs n_comparisons (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNcomparisonsSimple` | 2.04 | mean n_comparisons for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNcomparisonsModerate` | 3.03 | mean n_comparisons for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNcomparisonsChallenging` | 3.93 | mean n_comparisons for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoSqllentok` | 0.62 | Spearman rho label vs sql_len_tok (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanSqllentokSimple` | 20.38 | mean sql_len_tok for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanSqllentokModerate` | 30.26 | mean sql_len_tok for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanSqllentokChallenging` | 41.69 | mean sql_len_tok for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoNtables` | 0.33 | Spearman rho label vs n_tables (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNtablesSimple` | 1.77 | mean n_tables for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNtablesModerate` | 2.18 | mean n_tables for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNtablesChallenging` | 2.37 | mean n_tables for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoNselect` | 0.13 | Spearman rho label vs n_select (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNselectSimple` | 1.06 | mean n_select for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNselectModerate` | 1.11 | mean n_select for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanNselectChallenging` | 1.32 | mean n_select for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoHascase` | 0.28 | Spearman rho label vs has_case (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHascaseSimple` | 0.02 | mean has_case for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHascaseModerate` | 0.11 | mean has_case for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHascaseChallenging` | 0.30 | mean has_case for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoHasorder` | 0.03 | Spearman rho label vs has_order (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHasorderSimple` | 0.18 | mean has_order for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHasorderModerate` | 0.24 | mean has_order for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHasorderChallenging` | 0.15 | mean has_order for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoHaslimit` | 0.02 | Spearman rho label vs has_limit (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHaslimitSimple` | 0.18 | mean has_limit for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHaslimitModerate` | 0.23 | mean has_limit for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanHaslimitChallenging` | 0.15 | mean has_limit for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoQlen` | 0.41 | Spearman rho label vs q_len (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanQlenSimple` | 12.70 | mean q_len for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanQlenModerate` | 16.89 | mean q_len for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanQlenChallenging` | 18.91 | mean q_len for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\RhoEvidencelen` | 0.63 | Spearman rho label vs evidence_len (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanEvidencelenSimple` | 9.57 | mean evidence_len for simple (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanEvidencelenModerate` | 19.05 | mean evidence_len for moderate (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\MeanEvidencelenChallenging` | 31.77 | mean evidence_len for challenging (full dev) | out/table6_label_vs_structure_fulldev.csv | `python analysis.py` |
| `\JshareSimpleZero` | 35.7 | % of simple questions with 0 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareSimpleOne` | 55.1 | % of simple questions with 1 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareSimpleTwo` | 8.0 | % of simple questions with 2 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareSimpleThreeplus` | 1.2 | % of simple questions with 3+ joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareModerateZero` | 11.0 | % of moderate questions with 0 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareModerateOne` | 65.9 | % of moderate questions with 1 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareModerateTwo` | 19.2 | % of moderate questions with 2 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareModerateThreeplus` | 3.9 | % of moderate questions with 3+ joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareChallengingZero` | 9.0 | % of challenging questions with 0 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareChallengingOne` | 56.6 | % of challenging questions with 1 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareChallengingTwo` | 29.0 | % of challenging questions with 2 joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\JshareChallengingThreeplus` | 5.5 | % of challenging questions with 3+ joins (full dev) | out/table6c_joins_by_label.csv | `python analysis.py` |
| `\FailsLlamaEightbChallenging` | 116 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareLlamaEightbChallenging` | 57.8 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsLlamaEightbModerate` | 151 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareLlamaEightbModerate` | 60.3 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsLlamaEightbSimple` | 103 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareLlamaEightbSimple` | 74.8 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenOneFourbChallenging` | 81 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenOneFourbChallenging` | 88.9 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenOneFourbModerate` | 106 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenOneFourbModerate` | 95.3 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenOneFourbSimple` | 68 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenOneFourbSimple` | 88.2 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenThreebChallenging` | 109 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenThreebChallenging` | 46.8 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenThreebModerate` | 143 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenThreebModerate` | 39.9 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenThreebSimple` | 102 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenThreebSimple` | 52.0 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenSevenbChallenging` | 98 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenSevenbChallenging` | 69.4 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenSevenbModerate` | 128 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenSevenbModerate` | 78.9 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\FailsQwenSevenbSimple` | 84 | failures | out/table5_error_categories.csv | `python analysis.py` |
| `\EwshareQwenSevenbSimple` | 76.2 | % of failures that executed but returned wrong rows | out/table5_error_categories.csv | `python analysis.py` |
| `\HintQwenSevenbSimple` | 23.0 | simple: with hint - without hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbSimpleLo` | 17.0 | lo | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbSimpleHi` | 29.5 | hi | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbSimpleWith` | 58.0 | accuracy with hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbSimpleWithout` | 35.0 | accuracy without hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbSimpleP` | <0.001 | exact McNemar p (uncorrected) | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerate` | 22.1 | moderate: with hint - without hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateLo` | 16.1 | lo | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateHi` | 28.6 | hi | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateWith` | 35.7 | accuracy with hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateWithout` | 13.6 | accuracy without hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateP` | <0.001 | exact McNemar p (uncorrected) | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallenging` | 14.6 | challenging: with hint - without hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingLo` | 7.6 | lo | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingHi` | 22.2 | hi | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingWith` | 31.9 | accuracy with hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingWithout` | 17.4 | accuracy without hint | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingP` | <0.001 | exact McNemar p (uncorrected) | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingMinusSimple` | -8.4 | hint gain on challenging minus hint gain on simple | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingMinusSimpleLo` | -18.2 | lo | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbChallengingMinusSimpleHi` | 1.0 | hi | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateMinusSimple` | -0.9 | hint gain on moderate minus hint gain on simple | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateMinusSimpleLo` | -9.9 | lo | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\HintQwenSevenbModerateMinusSimpleHi` | 7.6 | hi | out/table8_evidence_ablation.csv | `python analysis.py` |
| `\ClQwenThreebSimpleOrig` | 51.8 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebSimpleClean` | 50.4 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebSimpleFtp` | 0 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebSimplePtf` | 2 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebSimpleN` | 139 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebSimpleNchg` | 26 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebSimpleFlipshare` | 0.0 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModerateOrig` | 29.0 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModerateClean` | 29.7 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModerateFtp` | 2 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModeratePtf` | 1 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModerateN` | 145 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModerateNchg` | 29 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebModerateFlipshare` | 1.9 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingOrig` | 24.7 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingClean` | 24.7 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingFtp` | 0 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingPtf` | 0 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingN` | 97 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingNchg` | 22 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebChallengingFlipshare` | 0.0 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllOrig` | 36.2 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllClean` | 36.0 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllFtp` | 2 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllPtf` | 3 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllN` | 381 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllNchg` | 77 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenThreebAllFlipshare` | 0.8 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimpleOrig` | 57.6 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimpleClean` | 57.6 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimpleFtp` | 4 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimplePtf` | 4 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimpleN` | 139 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimpleNchg` | 26 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbSimpleFlipshare` | 6.8 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModerateOrig` | 34.5 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModerateClean` | 37.9 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModerateFtp` | 5 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModeratePtf` | 0 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModerateN` | 145 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModerateNchg` | 29 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbModerateFlipshare` | 5.3 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingOrig` | 33.0 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingClean` | 32.0 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingFtp` | 1 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingPtf` | 2 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingN` | 97 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingNchg` | 22 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbChallengingFlipshare` | 1.5 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllOrig` | 42.5 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllClean` | 43.6 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllFtp` | 10 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllPtf` | 6 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllN` | 381 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllNchg` | 77 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenSevenbAllFlipshare` | 4.6 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimpleOrig` | 67.6 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimpleClean` | 67.6 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimpleFtp` | 3 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimplePtf` | 3 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimpleN` | 139 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimpleNchg` | 26 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbSimpleFlipshare` | 6.7 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModerateOrig` | 44.1 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModerateClean` | 47.6 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModerateFtp` | 5 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModeratePtf` | 0 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModerateN` | 145 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModerateNchg` | 29 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbModerateFlipshare` | 6.2 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingOrig` | 42.3 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingClean` | 43.3 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingFtp` | 2 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingPtf` | 1 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingN` | 97 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingNchg` | 22 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbChallengingFlipshare` | 3.6 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllOrig` | 52.2 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllClean` | 53.8 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllFtp` | 10 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllPtf` | 4 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllN` | 381 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllNchg` | 77 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClQwenOneFourbAllFlipshare` | 5.5 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimpleOrig` | 51.1 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimpleClean` | 52.5 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimpleFtp` | 3 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimplePtf` | 1 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimpleN` | 139 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimpleNchg` | 26 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbSimpleFlipshare` | 4.4 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModerateOrig` | 23.4 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModerateClean` | 25.5 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModerateFtp` | 3 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModeratePtf` | 0 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModerateN` | 145 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModerateNchg` | 29 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbModerateFlipshare` | 2.7 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingOrig` | 21.6 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingClean` | 23.7 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingFtp` | 2 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingPtf` | 0 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingN` | 97 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingNchg` | 22 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbChallengingFlipshare` | 2.6 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllOrig` | 33.1 | acc original gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllClean` | 34.9 | acc cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllFtp` | 8 | fail->pass | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllPtf` | 1 | pass->fail | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllN` | 381 | n same prompt | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllNchg` | 77 | gold SQL changed | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLlamaEightbAllFlipshare` | 3.1 | % of original failures that pass on cleaned gold | out/table9_clean_gold_rescoring.csv | `python analysis.py` |
| `\ClLabelChanged` | 21 | subset questions whose difficulty label differs in the cleaned release | out/table9b_clean_changes.csv | `python analysis.py` |
| `\ClTextChanged` | 161 | subset questions whose question or evidence text differs | out/table9b_clean_changes.csv | `python analysis.py` |
| `\AudBSimpleN` | 20 | n | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBSimpleBsuspect` | 7 | B_suspect | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBSimpleBsuspectandchanged` | 4 | B_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBSimpleBnotsuspectandchanged` | 2 | B_not_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBSimpleKappa` | 0.43 | kappa B suspect vs official change | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBModerateN` | 20 | n | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBModerateBsuspect` | 8 | B_suspect | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBModerateBsuspectandchanged` | 8 | B_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBModerateBnotsuspectandchanged` | 5 | B_not_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBModerateKappa` | 0.53 | kappa B suspect vs official change | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBChallengingN` | 20 | n | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBChallengingBsuspect` | 11 | B_suspect | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBChallengingBsuspectandchanged` | 3 | B_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBChallengingBnotsuspectandchanged` | 3 | B_not_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBChallengingKappa` | -0.06 | kappa B suspect vs official change | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBAllN` | 60 | n | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBAllBsuspect` | 26 | B_suspect | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBAllBsuspectandchanged` | 15 | B_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBAllBnotsuspectandchanged` | 10 | B_not_suspect_and_changed | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBAllKappa` | 0.28 | kappa B suspect vs official change | out/table10_auditB_vs_official.csv | `python analysis.py` |
| `\AudBcatWrongtableorcolumn` | 16 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatSuspectgoldSQL` | 9 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatAmbiguousquestion` | 8 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatIgnoredthehint` | 8 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatWrongfilterorvalue` | 7 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatWrongjoin` | 4 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatWrongaggregationorgrouping` | 4 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AudBcatOther` | 4 | B category count | out/table10b_auditB_categories.csv | `python analysis.py` |
| `\AnnBothChanged` | 3 | items both annotators flag as suspect that BIRD 2025 changed (SQL) | out/annotation_vs_official_cleaning.csv | `python analysis.py` |
| `\AnnKappacategory` | 0.50 | kappa_category | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnRawagreementcategory` | 56.7 | raw_agreement_category | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnN` | 30 | n | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnGoldsuspectAyes` | 5 | gold_suspect_A_yes | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnGoldsuspectByes` | 15 | gold_suspect_B_yes | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnKappagoldsuspect` | 0.33 | kappa_gold_suspect | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnGoldsuspectbothyes` | 5 | gold_suspect_both_yes | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnGoldsuspectbothyessimple` | 2/10 | gold_suspect_both_yes_simple | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnGoldsuspectbothyesmoderate` | 0/10 | gold_suspect_both_yes_moderate | out/annotation_kappa.csv | `python analysis.py` |
| `\AnnGoldsuspectbothyeschallenging` | 3/10 | gold_suspect_both_yes_challenging | out/annotation_kappa.csv | `python analysis.py` |
| `\DevN` | 1534 | dev questions | data/dev_20240627/dev.json | `python analysis.py` |
| `\DevNSimple` | 925 | dev simple | data/dev_20240627/dev.json | `python analysis.py` |
| `\DevNModerate` | 464 | dev moderate | data/dev_20240627/dev.json | `python analysis.py` |
| `\DevNChallenging` | 145 | dev challenging | data/dev_20240627/dev.json | `python analysis.py` |
| `\DevDbs` | 11 | databases | data/dev_20240627/dev.json | `python analysis.py` |
| `\SubsetN` | 545 | subset size before exclusions | subset.json | `python analysis.py` |
| `\ExcludedIds` | 518, 701 | gold timeouts | results/gold_status_orig.json | `python analysis.py` |
| `\ParseFail` | 0 | sqlglot parse failures (full dev) | features_full.csv | `python analysis.py` |
| `\MaxPromptTokens` | 2{,}203 | largest prompt (tokens) | results/res_*.csv | `python analysis.py` |
| `\LengthCutQwenSevenb` | 0 | outputs that hit the 1024-token limit | results/res_qwen7b.csv | `python analysis.py` |
| `\LengthCutQwenThreeb` | 0 | outputs that hit the 1024-token limit | results/res_qwen3b.csv | `python analysis.py` |
| `\LengthCutQwenOneFourb` | 0 | outputs that hit the 1024-token limit | results/res_qwen14b.csv | `python analysis.py` |
| `\LengthCutQwenSevenbnoev` | 0 | outputs that hit the 1024-token limit | results/res_qwen7b_noev.csv | `python analysis.py` |
| `\LengthCutLlamaEightb` | 1 | outputs that hit the 1024-token limit | results/res_llama8b.csv | `python analysis.py` |
| `\FirstCallSeconds` | 256 | pilot warm-up | results/preds_qwen7b.jsonl (first row) | `python analysis.py` |
| `\OllamaVersion` | 0.40.19 | Ollama version | results/meta_qwen7b.json | `python analysis.py` |
| `\CorrNjoinsSqllentok` | 0.59 | Pearson r n_joins vs sql_len_tok (subset) | out/feature_correlations.csv | `python analysis.py` |
| `\CorrNcomparisonsSqllentok` | 0.71 | Pearson r n_comparisons vs sql_len_tok (subset) | out/feature_correlations.csv | `python analysis.py` |
| `\CorrNestingSqllentok` | 0.42 | Pearson r nesting vs sql_len_tok (subset) | out/feature_correlations.csv | `python analysis.py` |
