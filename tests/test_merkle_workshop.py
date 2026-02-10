## Only use one active test file otherwise conflicting with each other!!!

#from script.make_merkle import DEFAULT_AMOUNT
#from eth_account._utils.signing import sign_message_hash
#from eth_keys.datatypes import PrivateKey
#from eth_utils import to_bytes
#
#
#proof = [bytes.fromhex("f884e61898c71567fd4f44aa020453ed544cb775949e2087043630858aa9e609"),
#         bytes.fromhex("f19a9e842b5a96e6e829203e375dfae8688610006eff2ecee5b1d5171631c970"),
#         bytes.fromhex("c7ea0e7a5122c7e558bd639ac163854d8dfde2099d7889fe28127629854a217c")
#]
#
#
#def test_user_can_claim(merkle, token, user):
#    starting_token_balance = token.balanceOf(user.address)
#    assert starting_token_balance == 0
#
#    message_hash = merkle.get_message_hash(user.address, DEFAULT_AMOUNT)
#    v, r, s, _ = sign_message_hash(PrivateKey(user.key), message_hash)
#
#    merkle.claim(user.address, DEFAULT_AMOUNT, proof, v, to_bytes(r), to_bytes(s))
#
#    ending_balance = token.balanceOf(user.address)
#
#    assert ending_balance == (starting_token_balance + DEFAULT_AMOUNT)