# Basilisk: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 3 |
| Statblocks | MM /monster/47, XMM /monster/56 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 366 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 90.0 cm (space 5 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- Eight-legged reptile that crawls low; dark grey to dark orange, commonly dull brown with a yellowish underbelly. `[basilisk.lore.01]`
- A single row of bony spines along the back, sometimes a curved nose horn; eyes glow pale green. `[basilisk.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.basilisk.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_petrifying_gaze | attack | required | bonus:Petrifying Gaze |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Slow metabolism: sluggish and clumsy, relies on its petrifying gaze and waits in its den for prey. `[basilisk.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
