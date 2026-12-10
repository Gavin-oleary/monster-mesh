# Young Red Shadow Dragon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | dragon / L / 13 |
| Statblocks | MM /monster/440 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 610 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 40 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Dark, translucent-scaled dragon that blends into darkness; horns point backward, spines fringe the neck, and the tail has a swimming fin. `[shadow-dragon.lore.01]`
- Often mistaken for a black dragon. `[shadow-dragon.lore.04]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.shadow_dragon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_shadow_breath | attack | required | action:Shadow Breath |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Crafty and devious, as clever as a gold dragon. `[shadow-dragon.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
