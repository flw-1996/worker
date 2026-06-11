
def is_moshell_coding_question(question: str) -> bool:

    question_lower = question.lower().strip()
    
    moshell_keywords = [
        'cell', 'amf', 'sector', 'du', 'ru', 'restart', 'enable', 'disable',
        'lock', 'unlock', 'block', 'deblock', 'check', 'get', 'set',
        'moshell', 'script', 'code', 'function', 'loop', 'if', 'else',
        'nrcelldu', 'eutrancellfdd', 'eutrancelltdd', 'gnbdufunction',
        'enodebfunction', 'nrsectorcarrier', 'sectorcarrier',
        'operationalstate', 'confb', 'deb', 'bl', 'acc', 'st',
        'configure', 'configuration', 'setup', 'create', 'delete', 'modify',
        'monitor', 'alarm', 'performance', 'troubleshoot', 'debug',
        'nr', 'lte', '5g', '4g', 'ran', 'ericsson', 'enodeb', 'gnodeb'
    ]
    
    operational_phrases = [
        'how to', 'how do i', 'how can i', 'show me', 'tell me how',
        'generate', 'create a', 'write a', 'make a', 'build a',
        'need to', 'want to', 'trying to', 'help me'
    ]
    
    has_operational_phrase = any(phrase in question_lower for phrase in operational_phrases)
    has_moshell_keyword = any(keyword in question_lower for keyword in moshell_keywords)
    
    if has_operational_phrase:
        return True

    if has_moshell_keyword:
        return True
    
    general_patterns = [
        'hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening',
        'howdy', 'hiya', 'sup', "what's up", 'yo', 'nice to meet you',
        'how are you', 'how do you do', 'how is it going',
        
        'who are you', 'what are you', 'what is this', 'what are you called',
        'what is your name', 'your name', 'tell me your name', 'are you a bot',
        'introduce yourself', 'tell me about yourself', 'describe yourself',
        'are you ai', 'are you human', 'are you chatbot', 'what kind of assistant',
        
        'what can you do', 'what do you do', 'what are your capabilities',
        'what can you help with', 'what are you for', 'what is your purpose',
        'how can you help', 'what functions do you have', 'what features',
        'what services',
        
        'how to use you', 'how do i use you', 'how to use this',
        'instructions for you', 'user guide',
        
        'thank you', 'thanks', 'thx', 'appreciate it', 'good job', 'well done',
        'nice', 'great', 'awesome', 'perfect', 'excellent',
        
        'test', 'testing', 'are you there', 'are you working', 'can you hear me',
        'ping', 'pong', 'ok', 'okay', 'yes', 'no', 'bye', 'goodbye', 'see you',
        
        '你好', '您好', '早上好', '下午好', '晚上好', '嗨', '哈喽', '晚安',
        '你好吗', '怎么样', '还好吗', '最近怎么样',
        
        '你是谁', '你是什么', '你叫什么', '你的名字', '你是哪个', '你是机器人吗',
        '介绍一下', '自我介绍', '介绍下自己', '说说你自己', '你是ai吗',
        '你是人工智能吗', '你是聊天机器人吗', '你是什么助手',
        
        '你能做什么', '你会什么', '你可以做什么', '你有什么功能',
        '你能帮我什么', '你的作用', '你是干什么的', '你是做什么的',
        '你能帮我做什么', '你有哪些功能',

        '怎么用你', '如何使用你', '用户指南', '操作指南',

        '谢谢', '谢谢你', '感谢', '不错', '棒',
        '很好', '很棒', '完美', '优秀', '精彩',

        '测试一下', '在吗', '在不在', '能听到吗', '有人吗',
        '再见', '拜拜', '下次见'
    ]
    
    for pattern in general_patterns:
        if pattern in question_lower:
            if not has_moshell_keyword and not has_operational_phrase:
                return False
    
    if len(question_lower.split()) <= 3:
        for pattern in general_patterns:
            if question_lower == pattern or question_lower.startswith(pattern):
                return False

    return has_moshell_keyword or has_operational_phrase
