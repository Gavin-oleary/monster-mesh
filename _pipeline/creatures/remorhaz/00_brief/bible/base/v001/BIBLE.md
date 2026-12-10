# Remorhaz: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / H / 11 |
| Statblocks | MM /monster/334, XMM /monster/371 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1067 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, burrow 30 ft |

## Appearance

Canon: 5e/5.5e.

- Ice-blue, many-legged insect-like body with flightless leathery wing fins and dagger teeth. `[remorhaz.lore.01]`
- Its back glows red-hot with inner fire. `[remorhaz.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.remorhaz.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_bite | attack | required | action:Bite |
| attack_swallow | attack | required | action:Swallow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Bursts from snow or ice to ambush; bites and swallows prey whole. `[remorhaz.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
