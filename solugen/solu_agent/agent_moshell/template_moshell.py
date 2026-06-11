# Moshell Command Templates of SC/License/MOM/Feature related operations

MOSHELL_COMMANDS = {
    'scg': {
        'description': 'Read system constants',
        'syntax': 'scg [<const>] [<namespace>]',
        'examples': [
            'scg                         # Read all system constants',
            'scg RP28                    # Read specific constant',
            'scg 915                     # Read constant by number',
            'scg RP28 > $var             # Save to variable',
            'scg RP28 NR-FR1-C1 > $var   # Read from specific namespace'
        ]
    },
    'scw': {
        'description': 'Write system constants',
        'syntax': 'scw const1:val1,const2:val2,... [<namespacelist>|all]',
        'examples': [
            'scw RP7:1,RP692:50          # Write multiple constants',
            'scw 915:14                  # Write single constant',
            'scw RP28:1,PP32:0 default,NR-FR1-C1  # Write to specific namespaces'
        ]
    },
    'scd': {
        'description': 'Reset system constants to default',
        'syntax': 'scd const1,const2,... [<namespacelist>|all]',
        'examples': [
            'scd RP28,PP32               # Reset specific constants',
            'scd 915                     # Reset single constant',
            'scd all                     # Reset all constants in default namespace',
            'scd all all                 # Reset all constants in all namespaces'
        ]
    },
    'set': {
        'description': 'Set single MO attribute',
        'syntax': 'set <MOgroup> <attribute> <value>',
        'examples': [
            'set NRCellDU=1 puschAllowedInDmrsSym true  # Set specific parameter for specific MO(cell)',
            'set . puschAllowedInDmrsSym true           # Set for all MOs(cells)',
            '# License operations:',
            '# Syntax: set SystemFunctions=1,Lm=1,FeatureState=<license_number> featureState <value>',
            'set SystemFunctions=1,Lm=1,FeatureState=CXC4010990 featureState ACTIVATED',
            'set SystemFunctions=1,Lm=1,FeatureState=CXC4010990 featureState DEACTIVATED',
            'set SystemFunctions=1,Lm=1,FeatureState=CXC4010990 featureState 1  # 1=ACTIVATED',
            'set SystemFunctions=1,Lm=1,FeatureState=CXC4010990 featureState 0  # 0=DEACTIVATED'
        ]
    },
    'setm': {
        'description': 'Set multiple MO attributes',
        'syntax': 'setm <MOgroup> <attr1> <val1> <attr2> <val2> ...',
        'examples': [
            'setm NRCellDU=1 puschAllowedInDmrsSym true maxNrofSymbolsPerSlotPusch 14'
        ]
    },
    'get': {
        'description': 'Get MO attributes and information',
        'syntax': 'get <mo_id> [<attribute>]',
        'examples': [
            'get NRCellDU=1                    # Get all attributes of specific MO',
            'get NRCellDU=1 puschAllowedInDmrsSym  # Get specific attribute',
            '# License operations:',
            '# Syntax: get <license_number>',
            'get CXC4010990                    # Get license info (short form)',
            'get SystemFunctions=1,Lm=1,FeatureState=CXC4010990  # Get license info (full path)'
        ]
    },
    'pmom': {
        'description': 'Print description of PM counters',
        'syntax': 'pmom[acdpo] [<moclass>] [<counter>] [<data-type>] [<flags>] [<description>]',
        'examples': [
            'pmom atmp                   # List all counters for AtmPort MO',
            'pmom atmp cell              # View AtmPort counters matching "cell"',
            'pmom atmp .                 # View all AtmPort counters',
            'pmomd . reject              # List counters matching "reject"',
            'pmomd . . . . reject        # List counters with "reject" in description',
            'pmomd . . sequence:long     # List counters of type sequence:long',
            'pmomd . . . peg             # List counters of type PEG',
            'pmomd . . . noreset         # List counters that do not reset at ROP'
        ]
    }
}
