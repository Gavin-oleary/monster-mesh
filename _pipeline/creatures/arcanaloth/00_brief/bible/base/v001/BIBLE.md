# Arcanaloth: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 12 |
| Statblocks | MM /monster/32, XMM /monster/35 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft, fly 30 ft, hover 30 ft |

## Appearance

Canon: 5e/5.5e.

- Humanoid body with the head of a fanged jackal and a pair of ivory horns. `[arcanaloth.lore.01]`
- Well groomed, in immaculate robes, often with a disgruntled expression. `[arcanaloth.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.arcanaloth.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| move_hover | move | required | hover |
| attack_claws | attack | required | action:Claws |
| attack_fiendish_burst | attack | required | action:Fiendish Burst |
| attack_banishing_claw | attack | required | action:Banishing Claw (Requires Soul Tome) |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Scholarly, mercenary negotiators and spellcasters. `[arcanaloth.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
