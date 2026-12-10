# Xorn: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | elemental / M / 5 |
| Statblocks | MM /monster/429, XMM /monster/483 |
| Body plan family | many_legged |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 152 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 76.0 cm (space 5 ft) |
| Movement | walk 20 ft, burrow 20 ft |

## Appearance

Canon: 5e/5.5e.

- Three-way symmetrical body: three arms, three legs and three stone-lidded eyes around a wide pebbly body, with a large toothed mouth on top. `[xorn.lore.01]`
- Arms end in sharp talons; the legs are short and stumpy; the body looks unusually heavy. `[xorn.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.xorn.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Glides through earth and stone mouth first, leaving no tunnel; can erupt from the floor to attack and sink back when hurt. `[xorn.lore.04]`
- Swings all three arms at foes around it; against one foe it rears on two legs to add its bite. `[xorn.lore.05]`
- Not hostile by default; bargains for gems, coins or magic metal, and may take them by force if starving. `[xorn.lore.06]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07, PD-11
