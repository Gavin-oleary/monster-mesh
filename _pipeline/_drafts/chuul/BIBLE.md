# Chuul: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 4 |
| Statblocks | MM /monster/81, XMM /monster/94 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 270 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 30 ft, swim 30 ft |

## Appearance

Canon: 5e/5.5e.

- Yellow-green lobster-like aberration with four long legs, two large claws, a hard exoskeleton, a fan tail, and paralysing tentacles around its mouth. `[chuul.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.chuul.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_pincer | attack | required | action:Pincer |
| attack_tentacles | attack | required | action:Tentacles |
| attack_paralyzing_tentacles | attack | required | action:Paralyzing Tentacles |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Wants only to be left alone and to eat people. `[chuul.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
