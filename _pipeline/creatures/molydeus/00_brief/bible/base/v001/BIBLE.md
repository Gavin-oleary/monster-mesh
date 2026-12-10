# Molydeus: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / H / 21 |
| Statblocks | MPMM /monster/158, MTF /monster/81 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 366 cm (provisional_lore) |
| Collision capsule | r 102.0 cm, half-height 183.0 cm (space 15 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Enormous muscular humanoid demon with crimson skin, clawed hands, a wolf or hyena head and a serpent growing from its neck. `[molydeus.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.molydeus.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_demonic_weapon | attack | required | action:Demonic Weapon |
| attack_snakebite | attack | required | action:Snakebite |
| attack_wolf_bite | attack | required | action:Wolf Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Faithful enforcer of its demon lord's will among other demons. `[molydeus.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
