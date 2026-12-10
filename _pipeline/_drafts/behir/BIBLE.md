# Behir: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / H / 11 |
| Statblocks | MM /monster/50, XMM /monster/59 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1219 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 340.0 cm (space 15 ft) |
| Movement | walk 50 ft, climb 50 ft |

## Appearance

Canon: 5e/5.5e.

- Serpentine body like a cross of centipede and crocodile, with twelve legs; ultramarine to deep blue scales fading to pale blue below. `[behir.lore.01]`
- Long narrow crocodilian head with curved black horns; three-toed clawed feet; teeth translucent and gem-like. `[behir.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.behir.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_constrict | attack | required | action:Constrict |
| attack_lightning_breath | attack | required | action:Lightning Breath |
| attack_swallow | attack | required | action:Swallow |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Climbs walls on its twelve legs, folds them to slither faster, breathes lightning, constricts and swallows prey whole. `[behir.lore.04]`
- After swallowing prey it goes dormant in a hiding place to digest. `[behir.lore.05]`

## Open conflicts

- size category

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
