def top_n (items, n):
    """Returns the top n items from the list.

    Args:
        items (array): list or array like object
        n (int): number of items to return

    Return:
        array: top n items from the list in decs order


    Egs:
        >>> top_n([1, 2, 3, 4, 5], 3)
        [5, 4, 3]

        >>> top_n(['apple', 'banana', 'cherry', 'date'], 2)
        ['date', 'cherry']
    """
    for i in range(n): # keep sorting until we have the top n items
        for j in range(len(items) - 1 -i):

            if items[j] > items[j + 1]: # if the current item is greater than the next item, swap them
                items[j], items[j + 1] = items[j + 1], items[j] # swap the items

    top_n = items[-n:] # get the top n items from the sorted list
    return top_n[::-1] # return the top n items in descending order