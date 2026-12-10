# Vrock: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 6 |
| Statblocks | MM /monster/408, XMM /monster/459 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 122.0 cm (space 10 ft) |
| Movement | walk 40 ft, fly 60 ft |

## Appearance

Canon: 5e/5.5e.

- Demon like a cross between a vulture and a human, with a long neck and beaked head. `[vrock.lore.01]`
- Grey feathered body and broad feathered wings; clawed hands and talons. `[vrock.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.vrock.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_beak | attack | required | action:Beak |
| attack_talons | attack | required | action:Talons |
| attack_spores | attack | required | action:Spores |
| attack_stunning_screech | attack | required | action:Stunning Screech (1/Day) |
| attack_shred | attack | required | action:Shred |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Attacks with beak and talons, releases spores and a stunning screech. `[vrock.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
