# Flameskull: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | undead / T / 4 |
| Statblocks | MM /monster/142, XMM /monster/154 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 30 cm (provisional_lore) |
| Collision capsule | r 17.0 cm, half-height 30.0 cm (space 2.5 ft) |
| Movement | walk 5 ft, fly 40 ft, hover 40 ft |

## Appearance

Canon: 5e/5.5e.

- A floating human skull, jaw included, wreathed in blazing green flame; emerald lights in the eye sockets. `[flameskull.lore.01]`
- Some are inscribed with runes; flame colour varies and flares when angry. `[flameskull.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.flameskull.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_fire_ray | attack | required | action:Fire Ray |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Fires rays from its eye sockets and casts the spells it knew in life; laughs madly. `[flameskull.lore.04]`
- Flies swiftly and silently; reforms after being shattered unless treated with holy water or dispel magic. `[flameskull.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
