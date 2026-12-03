#!/usr/bin/env python3

def return_evens(num_list):
    # Keep only the numbers that divide evenly by 2
    return [num for num in num_list if num % 2 == 0]


def make_exclamation(sentence_list):
    # Add an exclamation mark to the end of each sentence
    return [sentence + "!" for sentence in sentence_list]