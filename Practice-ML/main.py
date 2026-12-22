from pyparsing import dictOf


scores = {"MAE with no columns" : 17006.18194520548 , "MAE using mean" : 16953.229671232875 , "MAE using median" : 16925.11978082192 , "MAE using median and indicator": 16938.262630136986}

def get_lowest_error(dictionary):
    lowest = ""
    for name in dictionary:
        if lowest != "":
            if dictionary[name] > dictionary[lowest]:
                pass
            else:
                lowest = name
        else:
            lowest = name
    return lowest

print(get_lowest_error(scores))
