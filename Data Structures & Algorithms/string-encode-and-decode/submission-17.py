class Solution:
    
    def encode(self, strs: List[str]) -> str:
        #encode the llist of strings into a string
        encoded_str = ""
        for word in strs:
            #have a delimiter added the lenght of the string
            encoded_str += "#" + str(len(word)) + "#" + word
        return encoded_str
    #the decode function
    def decode(self, encoded_str: str) -> list:
        result = []
        #need one pointer
        i = 0
        while i < len(encoded_str):
            j = i + 1
            #a loop to check for valid lenght
            while encoded_str[j] != "#":
                j += 1
            word_lenght = int(encoded_str[i+1:j])
            j += 1
            #get the word
            word = encoded_str[j:j+word_lenght]
            result.append(word)
            i = j + word_lenght
        return result

    

        
