# Helmed Horror: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / M / 4 |
| Statblocks | MM /monster/219, XMM /monster/241 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft, fly 30 ft, hover 30 ft |

## Appearance

Canon: 5e/5.5e.

- An empty suit of plate armour with magical light flickering between the joints; visor nearly always down. `[helmed-horror.lore.01]`
- Often carries a greatsword or blade and shield; reference shows spiked black-and-red plate. `[helmed-horror.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.helmed_horror.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_longsword | attack | required | action:Longsword |
| attack_arcane_sword | attack | required | action:Arcane Sword |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Fights intelligently, can fly and imbue its weapon with elemental power; follows its commands relentlessly. `[helmed-horror.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
