# Ice Troll: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | giant / L / 8 |
| Statblocks | IDRotF /monster/40, RoT /monster/11 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Troll with translucent white, frost-rimed skin and long clawed limbs. `[ice-troll.lore.01]`
- Lanky, hunched build like other trolls, with icy blue tints. `[ice-troll.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.ice_troll.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- More cooperative than common trolls; mauls with claws and regenerates unless burned. `[ice-troll.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
