def security_key(data):
    visible=set()
    repeatednumber=0
    for ch in str (data):
        if ch in visible:
            repeatednumber += 1
            break
        else:
            visible.add(ch)
    return repeatednumber if repeatednumber > 0 else 



