"""Moshell语法结构定义 - 用于指导LLM生成符合规范的代码"""

MOSHELL_GRAMMAR = """
## Moshell Language Grammar (BNF)

<function> ::= "func" <name> <newline> <statements> "endfunc"

<statements> ::= <statement> | <statement> <newline> <statements>

<statement> ::= <command> | <loop> | <conditional> | <assignment> | <comment>

<assignment> ::= <variable> "=" <string_literal>
               | <variable> "=" <variable>
               | <variable> "=" <expression>
               | <command> ">" <variable>

<expression> ::= <variable> <operator> <variable>
               | <variable> <operator> <literal>

<operator> ::= "+" | "-" | "*" | "/"

<loop> ::= "for" <variable> "in" <list> <newline> <statements> "done"
         | "for ever" <newline> <statements> "done"

<conditional> ::= "if" <condition> <newline> <statements> "fi"
                | "if" <condition> <newline> <statements> "else" <newline> <statements> "fi"

<condition> ::= <variable> "~" <pattern>

<command> ::= "get" <mo_path> [<attributes>] [">" <$variable>]
            | "set" <mo_path> <attribute> <value>
            | "st" <mo_type>
            | "lt" ["all"]
            | "bl" <mo_path>
            | "deb" <mo_path>
            | "acc" <mo_path>
            | "print" <string>
            | "wait" <seconds>
            | "break"

<variable> ::= "$" <identifier>

<mo_path> ::= <mo_class> "=" <instance> ["," <mo_path>]

<attributes> ::= <attribute> ["|" <attributes>]

<comment> ::= "#" <text>
"""

SYNTAX_CONSTRAINTS = {
    "keywords": {
        "control_flow": ["func", "endfunc", "for", "done", "if", "fi", "break"],
        "commands": ["get", "set", "st", "lt", "bl", "deb", "acc", "print", "wait"],
        "forbidden": ["then", "elif", "endif", "loop", "endloop", "echo", "pr", "sleep"]
    },
    "operators": {
        "allowed": ["~", ">", ">>", "|", "="],
        "forbidden": ["==", "!=", "&&", "||"]
    },
    "patterns": {
        "variable": r"\$[a-zA-Z_][a-zA-Z0-9_]*",
        "mo_path": r"[A-Z][a-zA-Z0-9]*=[0-9]+",
        "comment": r"#.*",
        "assignment_examples": [
            "get ... > $var",
            "$var = \"string\"",
            "$var = $other_var",
            "$count = $counter + 1",
            "$result = $a + $b"
        ]
    }
}

SYNTAX_PATTERNS = {
    "simple_loop": """for $item in <list>
    <statements>
done""",
    
    "infinite_loop": """for ever
    <statements>
    if <condition>
        break
    fi
done""",
    
    "conditional_simple": """if $var ~ <pattern>
    <statements>
fi""",
    
    "conditional_with_else": """if $var ~ <pattern>
    <statements>
else
    <statements>
fi""",
    
    "get_command": "get <MO_path> <attribute> > $variable",
    
    "set_command": "set <MO_path> <attribute> <value>",
    
    "status_check": "st <mo_type>",
    
    "wait_pattern": "wait <seconds>"
}

MO_EXAMPLES = {
    "NR": {
        "cell": "GNBDUFunction=1,NRCellDU=1",
        "sector": "GNBDUFunction=1,NRSectorCarrier=1",
        "amf": "GNBCUCPFunction=1,TermPointToAmf=1"
    },
    "LTE": {
        "cell": "ENodeBFunction=1,EUtranCellFDD=1",
        "sector": "ENodeBFunction=1,SectorCarrier=1"
    }
}

MO_PATH_NOTE = """
IMPORTANT: MO paths like 'ENodeBFunction=1,EUtranCellFDD=1' are complete MOM (Managed Object Model) identifiers.
Do NOT break them down or explain parts separately. Use them as-is from templates.
"""

COMMON_ATTRIBUTES = [
    "operationalState",
    "administrativeState",
    "availabilityStatus",
    "cellState"
]

def get_syntax_guide() -> str:
    return f"""{MOSHELL_GRAMMAR}

## Syntax Constraints:
- Allowed keywords: {', '.join(SYNTAX_CONSTRAINTS['keywords']['control_flow'] + SYNTAX_CONSTRAINTS['keywords']['commands'])}
- Forbidden keywords: {', '.join(SYNTAX_CONSTRAINTS['keywords']['forbidden'])}
- Allowed operators: {', '.join(SYNTAX_CONSTRAINTS['operators']['allowed'])}
- Forbidden operators: {', '.join(SYNTAX_CONSTRAINTS['operators']['forbidden'])}

## Common Patterns:
{chr(10).join([f"- {name}: {pattern}" for name, pattern in SYNTAX_PATTERNS.items()])}
"""

def get_mo_examples(network_type: str = "NR") -> dict:
    return MO_EXAMPLES.get(network_type, MO_EXAMPLES["NR"])
