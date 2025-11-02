# pylint: disable=magic-value-comparison, missing-function-docstring, missing-module-docstring, no-self-use, too-many-public-methods

from panvoy import api


def test_parse_jrpn_url() -> None:
    assert api.parse_jrpn_url(
        'https://jrpn.jovial.com/run/index.html?state='
        'eAHFksGO3CAMht-FcyoZDAFyrXqo1JVWmkMrrfZAgslGTcKIZDrarubda2ZGW7'
        'WHXhtCIj7z2xj7Tfygsk15FZ1sxEb7Pq3jJro3sdB6-rSGfqYour2cqBHnaY35'
        '_BekU8kf87IE0aUwb0xepkhMjjOxj_0dby_5_DWXeJh-0h1eGhGn7TiH14ccGY'
        'okQTRiWncaqRymcb1zxfT8rjUte9vD8F10TwKllsar1miAKv49nxsxh23_xvoK'
        '0hxqZk-34_zzy8qFllxe60Vsey5hrKcwrUczWG1NkujAQ0zKoQWvWy-TQ6-1Ap'
        'mUUX3vJCiAfgAHkJiCk4Ml27dSsgx4-FaDQyd5tE451ZLhVUJrVQQvg9XoOCk2'
        '8t_IBAjgVVUA61jC_jEZawaPt1gcxDqbNPbXeGRJoee9NTafOLJ3jQOvZfWqo-'
        '0pXa01F-ut1ZoooNPptsMhBlPNLQ1IzDQYZ43knFnJV4Bt5Fj_-eHSHkseS1hq'
        'teZpJa6yRN-I4VQKd-AXRqKDRhTaT2U93DvHmOb2wvMfpsfM-g-Se_PztXMul1'
        '8BNtvi'
    ) == {
        'version': 1,
        'settings': {
            'menuEnabled': True,
            'windowEnabled': True,
            'euroComma': False,
            'hideComplement': False,
            'showWordSize': False,
        },
        'displayMode': 'f10',
        'integerSignMode': '2',
        'wordSize': 56,
        'stack': ['3141592654000', '0', '0', '0'],
        'lastX': '0',
        'flags': [False, False, False, False, False, False],
        'memory': {
            'storage': '56935c7475f138'
            '090df283709469'
            '1f83944201f252'
            'bb810200bc0800'
            'f201081c7e7b61'
            '10df0f0f964083'
            '81818682826e53'
            '81f3772d091a74'
            '3854086838551f'
            '03009283810083'
            '6822003f575c93'
            '0200bc108787f4'
            '3b01081e7e2390'
            '83081cf13d81f4'
            '3c830108684d7b'
            'ef830818090797'
            '744eea384f0108'
            '68833a508186ec'
            '3e010405875183'
            '7bef13836d3b00'
            '00000000000000'
            '00000000000000'
            '00000000000000'
            '00000000000000'
            '00000000000000'
            '00000000000000'
            '00000000000000'
            '00000000000000'
            '00000000000000',
            'program': {
                'lines': 139,
                'currentLine': 0,
                'returnStack': [55, 55, 55, 0],
                'returnStackPos': -1,
            },
            'I': '0',
        },
    }
