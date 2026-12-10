# Guardian Naga: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / L / 10 |
| Statblocks | MM /monster/212, XMM /monster/234 |
| Body plan family | serpentine |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 610 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 40 ft, climb 40 ft, swim 40 ft |

## Appearance

Canon: 5e/5.5e.

- Huge serpent with a human-like face; greenish-gold scales with a silvery triangle pattern down the back. `[guardian-naga.lore.01]`
- Frilled hood framing the face; no limbs. `[guardian-naga.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.guardian_naga.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_climb | move | required | climb |
| move_swim | move | required | swim |
| attack_bite | attack | required | action:Bite |
| attack_spit_poison | attack | required | action:Spit Poison |
| attack_poisonous_spittle | attack | required | action:Poisonous Spittle |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Guards sacred places; spits venom and bites; casts divine spells. `[guardian-naga.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
