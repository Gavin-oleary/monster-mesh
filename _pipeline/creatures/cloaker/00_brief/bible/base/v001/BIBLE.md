# Cloaker: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / L / 8 |
| Statblocks | MM /monster/83, XMM /monster/96 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 244 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 170.0 cm (space 10 ft) |
| Movement | walk 10 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- At rest it looks like a large dark leather cloak; spread out it resembles a leathery manta ray with a pale underside and eyes. `[cloaker.lore.01]`
- Long whip-like tail and two rows of eyes; ivory claws hidden along the cloak edge. `[cloaker.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.cloaker.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_tail | attack | required | action:Tail |
| attack_moan | attack | required | action:Moan |
| attack_phantasms | attack | required | action:Phantasms (Recharges after a Short or Long Rest) |
| attack_attach | attack | required | action:Attach |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Ambush predator that engulfs prey, lashes with its tail and uses a subsonic moan to frighten or weaken. `[cloaker.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
