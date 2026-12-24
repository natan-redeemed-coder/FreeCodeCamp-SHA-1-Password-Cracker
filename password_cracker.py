import hashlib


with open("top-10000-passwords.txt") as commonPasswordsFile:
    commonPasswords = [commonPassword.rstrip("\r\n") for commonPassword in commonPasswordsFile.readlines()]

with open("known-salts.txt") as knownSaltsFile:
    knownSalts = [knownSalt.rstrip("\r\n") for knownSalt in knownSaltsFile.readlines()]

commonHashesAndTheirPasswords = {hashlib.sha1(commonPassword.encode()).hexdigest(): commonPassword for commonPassword in commonPasswords}
commonHashesWithCommonSaltsPrependedAndTheirPasswords = {hashlib.sha1((knownSalt + password).encode()).hexdigest(): password for password in commonPasswords for knownSalt in knownSalts}
commonHashesWithCommonSaltsAppendedAndTheirPasswords = {hashlib.sha1((password + knownSalt).encode()).hexdigest(): password for password in commonPasswords for knownSalt in knownSalts}
commonHashesWithCommonSaltsPrependedOrAppendedAndTheirPasswords = (
    commonHashesAndTheirPasswords | commonHashesWithCommonSaltsPrependedAndTheirPasswords | commonHashesWithCommonSaltsAppendedAndTheirPasswords
)

        
def crack_sha1_hash(hash, use_salts = False):
    if use_salts:
        if hash in commonHashesWithCommonSaltsPrependedOrAppendedAndTheirPasswords:
            return commonHashesWithCommonSaltsPrependedOrAppendedAndTheirPasswords[hash]
    else:
        if hash in commonHashesAndTheirPasswords:
            return commonHashesAndTheirPasswords[hash]

    return "PASSWORD NOT IN DATABASE"