def count_specific_word(text,searchword):
    if not text or not searchword:
        return 0
    text_low=text.lower()
    searchword_low=searchword.lower()

    punctuation=".,!?':;[]()\""
    for char in punctuation:
        text_low=text_low.replace(char," ")

    word_list=text_low.split()

    count=0
    for word in word_list:
        if word==searchword_low:
            count+=1

    print(f'{searchword} occurs {count} times')
    return count



def identify_most_common_word(str):
    if not str:
        return None
    str_low=str.lower()

    punctuation=".,!?':;[]()\""
    for char in punctuation:
        str_low=str_low.replace(char," ")
    
    word_list=str_low.split()

    word_counts={}
    for word in word_list:
        if word in word_counts:
            word_counts[word]+=1
        word_counts[word]=1

    max_count=0
    most_common=None
    for word,count in word_counts.items():
        if count>max_count:
            max_count=count
            most_common=word

    print(f'The most common word is :{most_common} occuring :{max_count} times')
    return most_common


def calculate_average_word_length(str):
    if not str: 
        return 0
    
    punctuation=".,!?':;[]()\""
    for char in punctuation:
        str=str.replace(char," ")
    
    word_list=str.split()
    total_letters=0
    for word in word_list:
        total_letters+=len(word)
    
    average= total_letters/len(word_list)
    print(f'Average word length:{average}')
    return average


def count_paragraphs(str):
    if not str:
        return 1
    lines=str.splitlines()
    paragraph_count=0
    for line in lines:
        if line.strip():
            paragraph_count+=1

    print(f'Total paragraphs:{paragraph_count}')
    return paragraph_count



def count_sentences(str):
    if not str:
        return 1
    sentence_count=0
    punctuation=".!?"

    for char in str:
        if char in punctuation:
            sentence_count+=1
    print(f'Total sentences:{sentence_count}')
    return sentence_count