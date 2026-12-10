# Bearded Devil: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 3 |
| Statblocks | MM /monster/49, XMM /monster/58, WttHC /monster/2 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Muscular, often green-skinned devil with a wiry, maggot-ridden beard, pointed ears and a long tail. `[barbazu.lore.01]`
- Moist scaly skin, clawed hands and feet; almost always carries a huge saw-toothed glaive. `[barbazu.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.barbazu.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_beard | attack | required | action:Beard |
| attack_glaive | attack | required | action:Glaive |
| attack_infernal_glaive | attack | required | action:Infernal Glaive |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Volatile and cruel; attacks at the slightest provocation and can whip itself into a frenzy. `[barbazu.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
