# Griffon: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 2 |
| Statblocks | MM /monster/209, XMM /monster/230 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | classic_lod |
| Primary measure | length = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 76.0 cm (space 10 ft) |
| Movement | walk 30 ft, fly 80 ft |

## Appearance

Canon: 5e/5.5e.

- Muscular lion body and tail with an eagle's head, forelegs and wings. `[griffon.lore.01]`
- Large tufted ears unlike a true bird; forelegs are eagle-taloned (talons ~6 in) but as thick and strong as a lion's, not thin bird legs; very rugged chest to power the wings. `[griffon.lore.02]`
- Fur yellow/bronze to dark brown; feathers golden, often with black patterns; males have red undersides, females duller; colours darken with age. `[griffon.lore.03]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.griffon.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_beak | attack | required | action:Beak |
| attack_claws | attack | required | action:Claws |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Hunts in small prides from clifftop aeries; screeches on spotting horses and the pride dives together. Ignores a rider who abandons the horse but attacks riders who defend it. `[griffon.lore.05]`
- Aggressive and territorial; brutal aerial combat against flying intruders, tearing wings; plucks climbers off cliffs or knocks them down. `[griffon.lore.06]`
- Diurnal; can fly ~72 miles a day in three 3-hour legs with hour rests. Young are not combative. `[griffon.lore.07]`

## Open conflicts

- climate
- creature type

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-10
