# Manes: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / S / 1/8 |
| Statblocks | MM /monster/263, XMM /monster/288 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 91 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 45.5 cm (space 5 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- Pale, bloated, almost hairless demon crawling with maggots. `[mane.lore.01]`
- Weeping eyes, jagged teeth and cruel claws. `[mane.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.mane.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_claws | attack | required | action:Claws |
| attack_claw | attack | required | action:Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Mindless, hateful fodder that attacks any non-demon and forgets any order or weapon. `[mane.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
