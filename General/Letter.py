letter = '''Dear <|Name|>,
            You are selected!
            <|Date|>'''
print(letter.replace("<|Name|>","Harry").replace("<|Date|>","24th September 2050"))