# Palkeoramix decompiler. 

const Donated = 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110

def storage:
  donatedBanner is array of uint256 at storage 0

def DonatedBanner(): # not payable
  return donatedBanner[0 len donatedBanner.length]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  require 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110 != caller

def DonatorSetBanner(string img): # not payable
  require caller == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110
  donatedBanner[] = Array(len=img.length, data=img[all])

def Donate(string quote) payable: 
  require 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110 != caller
  log Quote(
        address Sent=caller,
        string Text=Array(len=quote.length, data=quote[all]),
        uint256 AmtDonate=call.value)

def Withdraw(): # not payable
  if 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110 != caller:
      log Quote(address Sent, string Text, uint256 AmtDonate):
                caller,
                96,
                0,
                34,
                'OMG CHEATER ATTEMPTING TO WITHDR',
                'AW',
  else:
      call caller with:
         value eth.balance(this.address) wei
           gas 2300 * is_zero(value) wei
      require ext_call.success

def DonatorInteract(string text): # not payable
  mem[128 len text.length] = text[all]
  require caller == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110
  mem[ceil32(text.length) + 128] = caller
  mem[ceil32(text.length) + 256 len ceil32(text.length)] = text[all], mem[text.length + 128 len ceil32(text.length) - text.length]
  if not text.length % 32:
      log Quote(address Sent, string Text, uint256 AmtDonate):
                caller,
                96,
                0,
                text.length,
                Mask(8 * text.length, -(8 * text.length) + 256, text[all], mem[text.length + 128 len ceil32(text.length) - text.length]) << (8 * text.length) - 256,
  else:
      mem[floor32(text.length) + ceil32(text.length) + 256] = mem[floor32(text.length) + ceil32(text.length) + -(text.length % 32) + 288 len text.length % 32]
      log Quote(address Sent, string Text, uint256 AmtDonate):
                caller,
                96,
                0,
                text.length,
                Mask(8 * ceil32(text.length), -(8 * ceil32(text.length)) + 256, text[all], mem[text.length + 128 len ceil32(text.length) - text.length]) << (8 * ceil32(text.length)) - 256,
                mem[(2 * ceil32(text.length)) + 256 len floor32(text.length) + -ceil32(text.length) + 32],


