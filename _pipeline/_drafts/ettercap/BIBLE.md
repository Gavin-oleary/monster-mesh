# Ettercap: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 2 |
| Statblocks | MM /monster/130, XMM /monster/147 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft, climb 30 ft |

## Appearance

Canon: 5e/5.5e.

- Hunched, grey-purple humanoid shape with a swollen pale underbelly. `[ettercap.lore.01]`
- Spider-like face with fangs and clustered eyes; hard black chitin claws in place of hands and feet. `[ettercap.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.ettercap.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| attack_bite | attack | required | action:Bite |
| attack_claws | attack | required | action:Claws |
| attack_web | attack | required | action:Web |
| attack_claw | attack | required | action:Claw |
| attack_web_strand | attack | required | action:Web Strand |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Cowardly and vicious: prefers to trap foes in sticky webs it spins, then bites with a weakening venom. `[ettercap.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
