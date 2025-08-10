import hashlib

def crack_sha1_hash(hash, use_salts = False):
    file_passwords = open("top-10000-passwords.txt", "r")
    file_salts = open("known-salts.txt", "r")
    # print(file_passwords.readlines())
    password_list = file_passwords.readlines() # Reads all lines into a list
    salt_list = file_salts.readlines() # Reads all lines into a list
    # print(password_list)
    file_passwords.close()
    file_salts.close()
    # print(type(hash))
    

    if use_salts == True:
        for pswd in password_list:
            new_pswd = pswd.replace("\n", "")
            for slt in salt_list:
                slt_new = slt.replace("\n", "")
                # print(slt_new)
                salted_pswd = slt_new + new_pswd
                # print(salted_pswd)
                # hash object
                sha1_hash = hashlib.sha1()

                # Update the hash object with the data (encoded as bytes)
                sha1_hash.update(salted_pswd.encode('utf-8'))

                # Get the hexadecimal representation of the hash
                hex_digest = sha1_hash.hexdigest()

                if hex_digest == hash:
                    # print(new_pswd)
                    return new_pswd
                
                salted_pswd = new_pswd + slt_new

                sha1_hash = hashlib.sha1()
                
                sha1_hash.update(salted_pswd.encode('utf-8'))

                hex_digest = sha1_hash.hexdigest()

                if hex_digest == hash:
                    # print(new_pswd)
                    return new_pswd
                
    else:
        for pswd in password_list:
            # print(pswd)
            new_pswd = pswd.replace("\n", "")
            # hash object
            sha1_hash = hashlib.sha1()

            # Update the hash object with the data (encoded as bytes)
            sha1_hash.update(new_pswd.encode('utf-8'))

            # Get the hexadecimal representation of the hash
            hex_digest = sha1_hash.hexdigest()
            # print(type(hex_digest))
            if hex_digest == hash:
                # print('match')
                return new_pswd

    return "PASSWORD NOT IN DATABASE"

crack_sha1_hash("da5a4e8cf89539e66097acd2f8af128acae2f8ae", use_salts=True)