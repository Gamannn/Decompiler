# Palkeoramix decompiler. 

const name = Array(len=36, data='preICO for HumansOnly.Network on', ' ETH', Mask(32, -256, 'preICO for HumansOnly.Network on', ' ETH') << 256)
const preICOregulations = Array(len=191, data=0x526567756c6174696f6e73206f662049434f20616e642070726549434f20616e64207573616765206f66207468697320736d617274636f6e7472616374206172652070726573656e742061742077656273697465202068756d616e734f6e6c792e6e6574776f726b20616e64206279207573696e67207468697320736d617274636f6e747261637420796f7520636f6d6d6974207468617420796f752061636365707420616e642077696c6c20666f6c6c6f772074686f73652072756c6500, mem[351 len 1] >> 1024, Mask(248, -1280, mem[351 len 1]) << 1280)
const decimals = 18
const tokenCreationMinConversion = 1000 * 10^18
const oneday = 5138
const onehour = 218
const tokenCreationCap = 283000000 * 10^18
const token18KstepCAP = 23800000 * 10^18
const symbol = 'HON'
const tokenXstepCAP = 5800000 * 10^18
const oneweek = 36028
const tokenCreationRate = 1000
const tokenSEEDcap = 800000 * 10^18

def storage:
  fundingStartBlock is uint256 at storage 0
  blackFridayEndBlock is uint256 at storage 1
  fundingEndBlock is uint256 at storage 2
  funding is uint8 at storage 3
  refundstate is uint8 at storage 3 offset 8
  migratestate is uint8 at storage 3 offset 16
  hon1ninjaAddress is address at storage 3 offset 24
  stor3 is uint256 at storage 3 offset 16
  stor3 is uint256 at storage 3 offset 8
  hon2backupAddress is address at storage 4
  migrationMasterAddress is address at storage 5
  totalSupply is uint256 at storage 6
  stor7 is uint256 at storage 7
  balanceOf is mapping of uint256 at storage 8
  stor9 is mapping of uint256 at storage 9
  totalMigrated is uint256 at storage 10

def totalSupply(): # not payable
  return totalSupply

def hon1ninja(): # not payable
  return hon1ninjaAddress

def blackFridayEndBlock(): # not payable
  return blackFridayEndBlock

def migrationMaster(): # not payable
  return migrationMasterAddress

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def fundingEndBlock(): # not payable
  return fundingEndBlock

def totalMigrated(): # not payable
  return totalMigrated

def hon2backup(): # not payable
  return hon2backupAddress

def funding(): # not payable
  return bool(funding)

def fundingStartBlock(): # not payable
  return fundingStartBlock

def refundstate(): # not payable
  return bool(refundstate)

def migratestate(): # not payable
  return bool(migratestate)

#
#  Regular functions
#

def turnrefund(): # not payable
  require caller == hon1ninjaAddress
  Mask(248, 0, stor3.field_8) = Mask(248, 0, not bool(refundstate))

def turnmigrate(): # not payable
  require caller == migrationMasterAddress
  Mask(240, 0, stor3.field_16) = Mask(240, 0, not bool(migratestate))

def Partial8Transfer(): # not payable
  call hon1ninjaAddress with:
     value eth.balance(this.address) - 10^17 wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def Partial8Send(): # not payable
  require caller == hon1ninjaAddress
  call hon1ninjaAddress with:
     value eth.balance(this.address) - 10^18 wei
       gas 2300 * is_zero(value) wei

def finalizebackup(): # not payable
  require block.number > fundingEndBlock + 10276
  funding = 0
  call hon2backupAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def migrate(uint256 _pid): # not payable
  require not migratestate
  require _pid
  require _pid <= balanceOf[caller]
  balanceOf[caller] -= _pid
  totalSupply -= _pid
  totalMigrated += _pid

def refundTRA(): # not payable
  require refundstate
  require stor9[caller]
  stor9[caller] = 0
  totalSupply -= balanceOf[caller]
  log Refund(
        address investor=(stor9[caller] / 1000),
        uint256 weiAmount=caller)
  call caller with:
     value stor9[caller] / 1000 wei
       gas 2300 * is_zero(value) wei
  require ext_call.success

def transfer(address recipient, uint256 amount): # not payable
  if migrationMasterAddress != caller:
      require block.number >= fundingEndBlock + 72056
  if balanceOf[caller] < amount:
      return 0
  if amount <= 0:
      return 0
  balanceOf[caller] -= amount
  balanceOf[address(recipient)] += amount
  log Transfer(
        address from=amount,
        address to=caller,
        uint256 value=recipient)
  return 1

def finalize(): # not payable
  require caller == migrationMasterAddress
  require caller == hon1ninjaAddress
  require caller == hon2backupAddress
  funding = 0
  call hon1ninjaAddress with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  require ext_call.success
  totalSupply = 283000000 * 10^18
  balanceOf[stor5] = balanceOf[stor5] + -totalSupply + 283000000 * 10^18
  log Transfer(
        address from=(-totalSupply + 283000000 * 10^18),
        address to=0,
        uint256 value=migrationMasterAddress)

def createHONtokens(address holder) payable: 
  require funding
  require block.number >= fundingStartBlock
  require block.number <= fundingEndBlock
  require call.value
  require call.value <= -totalSupply + 283000000 * 10^18 / 1000
  stor7 = 1000
  if totalSupply < 800000 * 10^18:
      stor7 = 1800
  if totalSupply <= 5800000 * 10^18:
      if block.number < blackFridayEndBlock:
          stor7 = 3 * stor7
  else:
      stor7 = 750
      if totalSupply > 23800000 * 10^18:
          stor7 = 750
      if block.number < blackFridayEndBlock:
          stor7 = 3 * stor7
  totalSupply += call.value * stor7
  balanceOf[address(holder)] += call.value * stor7
  stor9[address(holder)] += 1000 * call.value
  log Transfer(
        address from=(call.value * stor7),
        address to=0,
        uint256 value=holder)
  totalSupply += 18 * call.value * stor7 / 100
  balanceOf[stor5] += 18 * call.value * stor7 / 100
  log Transfer(
        address from=(18 * call.value * stor7 / 100),
        address to=0,
        uint256 value=migrationMasterAddress)

def _fallback(?) payable: # default function
  if funding:
      require funding
      require block.number >= fundingStartBlock
      require block.number <= fundingEndBlock
      require call.value
      require call.value <= -totalSupply + 283000000 * 10^18 / 1000
      stor7 = 1000
      if totalSupply < 800000 * 10^18:
          stor7 = 1800
      if totalSupply <= 5800000 * 10^18:
          if block.number < blackFridayEndBlock:
              stor7 = 3 * stor7
      else:
          stor7 = 750
          if totalSupply > 23800000 * 10^18:
              stor7 = 750
          if block.number < blackFridayEndBlock:
              stor7 = 3 * stor7
      totalSupply += call.value * stor7
      balanceOf[caller] += call.value * stor7
      stor9[caller] += 1000 * call.value
      log Transfer(
            address from=(call.value * stor7),
            address to=0,
            uint256 value=caller)
      totalSupply += 18 * call.value * stor7 / 100
      balanceOf[stor5] += 18 * call.value * stor7 / 100
      log Transfer(
            address from=(18 * call.value * stor7 / 100),
            address to=0,
            uint256 value=migrationMasterAddress)


