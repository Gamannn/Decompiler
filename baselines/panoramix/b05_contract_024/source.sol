# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  costWei is uint256 at storage 1
  enabled is uint8 at storage 2

def enabled(): # not payable
  return bool(enabled)

def costWei(): # not payable
  return costWei

def owner(): # not payable
  return owner

#
#  Regular functions
#

def _fallback(?) payable: # default function
  revert

def transferOwnership(address newOwner): # not payable
  require owner == caller
  owner = newOwner

def changeCost(uint256 newCost): # not payable
  require owner == caller
  costWei = newCost
  log UpdateCost(uint256 newCost=newCost)

def enableContract(): # not payable
  require owner == caller
  enabled = 1
  log UpdateEnabled(string newStatus=Array(len=24, data='Texting has been enabled'))

def pauseContract(): # not payable
  require owner == caller
  enabled = 0
  log UpdateEnabled(string newStatus=Array(len=25, data='Texting has been disabled'))

def withdraw(): # not payable
  require owner == caller
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def sendText(string phoneNumber, string textBody) payable: 
  mem[128 len phoneNumber.length] = phoneNumber[all]
  mem[ceil32(phoneNumber.length) + 128] = textBody.length
  mem[ceil32(phoneNumber.length) + 160 len textBody.length] = textBody[all]
  require enabled
  require call.value >= costWei
  mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 160] = 64
  mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 224] = phoneNumber.length
  if not phoneNumber.length:
      mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 192] = phoneNumber.length + 96
      mem[phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 256] = textBody.length
      if not textBody.length:
          if not textBody.length % 32:
              log NewText(
                    string number=Array(len=phoneNumber.length, data=mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 256 len textBody.length + phoneNumber.length + 32]),
                    string message=phoneNumber.length + 96)
          else:
              mem[floor32(textBody.length) + phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 288] = mem[floor32(textBody.length) + phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + -(textBody.length % 32) + 320 len textBody.length % 32]
              log NewText(
                    string number=Array(len=phoneNumber.length, data=mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 256 len floor32(textBody.length) + phoneNumber.length + 64]),
                    string message=phoneNumber.length + 96)
      else:
          mem[phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 288] = mem[ceil32(phoneNumber.length) + 160]
          mem[phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 320 len floor32(textBody.length - 1)] = mem[ceil32(phoneNumber.length) + 192 len floor32(textBody.length - 1)]
          if not textBody.length % 32:
              log NewText(
                    string number=Array(len=phoneNumber.length, data=mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 256 len textBody.length + phoneNumber.length + 32]),
                    string message=phoneNumber.length + 96)
          else:
              mem[floor32(textBody.length) + phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 288] = mem[floor32(textBody.length) + phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + -(textBody.length % 32) + 320 len textBody.length % 32]
              log NewText(
                    string number=Array(len=phoneNumber.length, data=mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 256 len phoneNumber.length + 32], mem[ceil32(phoneNumber.length) + 160], mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + phoneNumber.length + 320 len floor32(textBody.length)]),
                    string message=phoneNumber.length + 96)
  else:
      mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 256] = mem[128]
      mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 288 len floor32(phoneNumber.length - 1)] = mem[160 len floor32(phoneNumber.length - 1)]
      mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 192] = phoneNumber.length + 96
      mem[phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 256] = textBody.length
      if textBody.length:
          mem[phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 288] = mem[ceil32(phoneNumber.length) + 160]
          mem[phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 320 len floor32(textBody.length - 1)] = mem[ceil32(phoneNumber.length) + 192 len floor32(textBody.length - 1)]
      if not textBody.length % 32:
          log NewText(
                string number=Array(len=phoneNumber.length, data=mem[128], mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 288 len textBody.length + phoneNumber.length]),
                string message=phoneNumber.length + 96)
      else:
          mem[floor32(textBody.length) + phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + 288] = mem[floor32(textBody.length) + phoneNumber.length + ceil32(phoneNumber.length) + ceil32(textBody.length) + -(textBody.length % 32) + 320 len textBody.length % 32]
          log NewText(
                string number=Array(len=phoneNumber.length, data=mem[128], mem[ceil32(phoneNumber.length) + ceil32(textBody.length) + 288 len floor32(textBody.length) + phoneNumber.length + 32]),
                string message=phoneNumber.length + 96)


