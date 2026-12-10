# Adult Time Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / H / 18 |
| Statblocks | MPP /monster/0 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1200 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 40 ft, climb 40 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Smooth, ridgeless dragon with close silvery scales, a long spike behind the head and a forked tail tip. `[time-dragon.lore.01]`
- Hourglass-shaped triangular wings; with age the scales darken and an hourglass mask and black stripes appear. `[time-dragon.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.time_dragon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| move_fly | move | required | fly |
| attack_rend | attack | required | action:Rend |
| attack_time_breath | attack | required | action:Time Breath |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Epoch dragons concerned with the flow of time. `[time-dragon.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
