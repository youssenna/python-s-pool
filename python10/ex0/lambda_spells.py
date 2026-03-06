def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x.get('power'), reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x.get('power') >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: "* " + x + ' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda mage: mage.get('power'))
    min_power = min(mages, key=lambda mage: mage.get('power'))
    avg_power = sum(map(lambda x: x.get('power'), mages)) / len(mages)
    return {
        'max_power': max_power.get('power'),
        'min_power': min_power.get('power'),
        'avg_power': round(avg_power, 2)
    }


def main():
    artifacts = [
        {
            'name': 'Wind Cloak',
            'power': 105,
            'type': 'focus'
        },
        {
            'name': 'Earth Shield',
            'power': 95,
            'type': 'relic'
        },
        {
            'name': 'Crystal Orb',
            'power': 98,
            'type': 'relic'
        },
        {
            'name': 'Ice Wand',
            'power': 68,
            'type': 'relic'
        }
    ]

    # mages = [
    #     {
    #         'name': 'Kai',
    #         'power': 3,
    #         'element': 'ice'
    #     },
    #     {
    #         'name': 'Phoenix',
    #         'power': 3.129999,
    #         'element': 'shadow'
    #     },
    #     {
    #         'name': 'Zara',
    #         'power': 13,
    #         'element': 'lightning'
    #     },
    #     {
    #         'name': 'River',
    #         'power': 42,
    #         'element': 'water'
    #     },
    #     {
    #         'name': 'Nova',
    #         'power': 33,
    #         'element': 'light'
    #     }
    # ]

    spells = [
        'meteor',
        'shield',
        'tsunami',
        'flash'
    ]
    sorted_artifact = artifact_sorter(artifacts)
    print('\nTesting artifact sorter...')
    len_art = len(sorted_artifact)
    for art in sorted_artifact:
        print(art.get('name'), f'({art.get('power')} power)', end='')
        len_art -= 1
        if len_art:
            print(' comes before', end=' ')
    print()

    # print("\nTesting power filter...")
    # mages_ = power_filter(mages, 20)
    # for mag in mages_:
    #     print(mag.get('name'), f'({mag.get('power')} power) ', end='')

    spel = spell_transformer(spells)
    print('\nTesting spell transformer...')
    for s in spel:
        print(s, end=' ')

    # print()
    # stats = mage_stats(mages)

    # print(stats)
    print()


if __name__ == "__main__":
    main()
