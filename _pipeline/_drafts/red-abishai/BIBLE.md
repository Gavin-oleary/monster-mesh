# Red Abishai: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 19 |
| Statblocks | MPMM /monster/184, MTF /monster/97 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 122.0 cm (space 5 ft) |
| Movement | walk 30 ft, fly 50 ft |

## Appearance

Canon: 5e/5.5e.

- Red-scaled, winged devil resembling a red dragon in humanoid form. `[red-abishai.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.red_abishai.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_frightful_presence | attack | required | action:Frightful Presence |
| attack_power_of_the_dragon_queen | attack | required | action:Power of the Dragon Queen |
| attack_morningstar | attack | required | action:Morningstar |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Most powerful of the abishai; believes itself chosen by Tiamat. `[red-abishai.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
