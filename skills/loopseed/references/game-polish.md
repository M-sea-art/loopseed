# Game polish / 游戏体验打磨

Read the relevant section and the closing verification guidance when the symptom is clear. If several symptoms overlap, follow each plausible section. If unsure, scan all three. Start with the reported conditions and the simplest matching control. When the cause is known, skip the fork. Otherwise use a single trace or reversible comparison. Treat the examples as hypotheses and preserve the project's style, rules and scope.

- [A character looks out of place / 位置异常](#placement)
- [An impact seems to stall everything / 卡顿与顿帧](#motion)
- [Skipping an animation seems to change luck / 奖励与随机](#rewards)

## Placement

A guest appears to sleep beside a bunk. Replay a good and a bad approach with the same guest and bunk. Overlay the actual support surface, target, body and pose anchors. Find the first separation before, during or after the transition. If the report mentions crowds, compare a solo arrival with simultaneous arrivals. Only investigate contention when there is evidence for it.

| Observation | Try first | Protect |
|---|---|---|
| The pose begins before arrival | Check the transition guard against actual arrival and valid ownership. | Correct behavior on cancellation and re-entry |
| Two active claims on a single place | Inspect reservation, cancellation and release. Apply the existing fallback when no place is free. | No stolen place, lost reservation or stranded guest |
| One owner, wrong body position | Compare pose and support anchors in the same coordinate space. Check the parent transform and the transition into the pose. | No extra movement of the simulation body |
| Positions agree, a camera move exposes the body above the covers | Inspect within-object layers separately from depth ordering between objects. Move the camera both ways. | Correct occlusion at normal scale without hiding interaction |

An empty bunk and a missing claim may be valid during a transition. Verify the state at which occupancy is promised. Reuse [resource reservation and invariants](cognitive-primitives-catalog.md) when ownership is the failing layer.

## Motion

An impact feels sticky. Before tuning timing, line up three signals around the same event in one recording: displayed frame intervals, simulation ticks and the progress of an unrelated moving actor. Include the relevant actor's next legal action if input responsiveness is in question.

- If displayed frames arrive steadily but unrelated progress stops, inspect clock ownership, shared early exits and pause commands. Use an actor known to be moving. For local hitstop, keep unrelated actors advancing. Preserve explicit global pauses.
- If display intervals spike while the simulation advances, inspect a profile of that span. Compare the first and repeated occurrence. Confirm the measured hotspot before changing resource loading or pooling.
- If only the intended actors pause, distinguish presentation hold from rule-level inability to act. Compare the first allowed action with the input and visible recovery. Do not silently change that window.

If signals disagree or both clocks stall, correlate pause commands with the profile before attributing a cause. For a design decision, compare the unchanged and changed versions under identical input. Protect the project’s key timing reference (for example, the audio clock and next-beat judgment in a rhythm game). Keep the effect only if its benefit survives that comparison.

Check at normal speed and frame by frame. Preserve event counts and ordering. The instant of contact, a visual emphasis frame and the moment control returns can be distinct. If readability is the goal, try removing distracting feedback before adding a flash.

## Rewards

A player reports better results when a reveal is skipped. Replay from the same save, build, initial random state and inputs except for the skip. Align runs by logical event, including the **following** draw. Find the first divergence in the random call trace and compare actual grants. A shared seed alone cannot tell you where two paths diverge.

Match the claim. To test whether a skip **changes** a result, reproduce the first differing event. To test whether a skip **increases** a rate, compare multiple paired seeds over equal opportunities. Count the claimed outcome in committed rewards, including consecutive outcomes if relevant. Report the denominator and uncertainty. A changed sequence alone cannot demonstrate better odds.

| Earliest meaningful difference | Check before changing anything |
|---|---|
| Extra callback for the same claim | Compare transaction identity, committed ledger and inventory delta. Repeated notifications may have a single committed result. Distinguish a legitimate second claim. |
| Same grant, different later draw | Trace stream identity, caller and draw index for rules and effects. Test presentation isolation without silently changing existing save or replay semantics. |
| Same rule history and inventory | Compare what was shown, when it was confirmed and whether the player can inspect the result after skipping. Keep odds unchanged. |

A presentation-only intervention must preserve authoritative events, including future outcomes under the matched inputs. Declare ignored presentation fields in advance. If the first fault is in rules outside the assignment, report it with the reproducer. Do not hide it in the interface.

## Carry the distinction forward

Use the [existing quality methods](quality-methods.md) to compare the chosen change with its baseline and revisit the strongest counterexample. An observed improvement in one project can motivate a test elsewhere. It grants no new authority. If the project is unavailable, offer the proposed check and label the gap.

Thanks to [Meta Alchemist (@meta_alchemist)](https://x.com/meta_alchemist/status/2132415643630579765) for the 95-term game development guide and the idea of combining precise vocabulary with player-visible goals. The diagnostic examples and checks here are LoopSeed's own.
