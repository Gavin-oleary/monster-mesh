# Hippogriff: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 1 |
| Statblocks | MM /monster/222, XMM /monster/244 |
| Body plan family | winged_quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 300 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, fly 60 ft |

## Appearance

Canon: 5e/5.5e.

- Body of a horse with the wings and head of a hawk or eagle; taloned forelegs and hoofed hind legs. `[hippogriff.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.hippogriff.base` | - |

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

- Can be trained as a flying mount. `[hippogriff.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
