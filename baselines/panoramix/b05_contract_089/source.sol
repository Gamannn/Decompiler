# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  realitioAddress is address at storage 1
  arbitration_bounties is mapping of uint256 at storage 2
  stor3 is uint256 at storage 3
  stor4 is mapping of uint256 at storage 4
  metadata is array of uint256 at storage 5

def realitycheck(): # not payable
  return realitioAddress

def metadata(): # not payable
  return metadata[0 len metadata.length]

def owner(): # not payable
  return owner

def arbitration_bounties(bytes32 _param1): # not payable
  return arbitration_bounties[_param1]

def realitio(): # not payable
  return realitioAddress

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def transferOwnership(address newOwner): # not payable
  require caller == owner
  owner = newOwner

def setDisputeFee(uint256 fee): # not payable
  require caller == owner
  stor3 = fee
  log LogSetDisputeFee(uint256 fee=fee)

def setRealitio(address addr): # not payable
  require caller == owner
  realitioAddress = addr
  log LogSetRealitio(address realitio=addr)

def getDisputeFee(bytes32 question_id): # not payable
  if 0 < stor4[question_id]:
      return stor4[question_id]
  return stor3

def setMetaData(string _metadata): # not payable
  require caller == owner
  metadata[] = Array(len=_metadata.length, data=_metadata[all])

def callWithdraw(): # not payable
  require caller == owner
  require ext_code.size(realitioAddress)
  call realitioAddress.withdraw() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def withdraw(address _asset): # not payable
  require caller == owner
  call _asset with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def setCustomDisputeFee(bytes32 question_id, uint256 fee): # not payable
  require caller == owner
  stor4[question_id] = fee
  log LogSetCustomDisputeFee(
        bytes32 question_id=fee,
        uint256 fee=question_id)

def setQuestionFee(uint256 fee): # not payable
  require caller == owner
  require ext_code.size(realitioAddress)
  call realitioAddress.setQuestionFee(uint256 fee) with:
       gas gas_remaining wei
      args fee
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  log LogSetQuestionFee(uint256 fee=fee)

def submitAnswerByArbitrator(bytes32 question_id, bytes32 answer, address answerer): # not payable
  require caller == owner
  arbitration_bounties[question_id] = 0
  require ext_code.size(realitioAddress)
  call realitioAddress.submitAnswerByArbitrator(bytes32 question_id, bytes32 answer, address answerer) with:
       gas gas_remaining wei
      args question_id, answer, answerer
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def requestArbitration(bytes32 _questionID, uint256 _maxPrevious) payable: 
  if 0 < stor4[_questionID]:
      if stor4[_questionID] <= 0:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                      'The arbitrator must have set a non-zero fee for the question'
      arbitration_bounties[_questionID] += call.value
      require ext_code.size(realitioAddress)
      if call.value + arbitration_bounties[_questionID] >= stor4[_questionID]:
          call realitioAddress.notifyOfArbitrationRequest(bytes32 question_id, address requester, uint256 max_previous) with:
               gas gas_remaining wei
              args _questionID, caller, _maxPrevious
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log LogRequestArbitration(
                bytes32 question_id=call.value,
                uint256 fee_paid=caller,
                address requester=0,
                uint256 remaining=_questionID)
          return 1
      call realitioAddress.isFinalized(bytes32 question_id) with:
           gas gas_remaining wei
          args _questionID
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0]:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'The question must not have been finalized'
      log LogRequestArbitration(
            bytes32 question_id=call.value,
            uint256 fee_paid=caller,
            address requester=stor4[_questionID] - call.value - arbitration_bounties[_questionID],
            uint256 remaining=_questionID)
  else:
      if stor3 <= 0:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                      'The arbitrator must have set a non-zero fee for the question'
      arbitration_bounties[_questionID] += call.value
      require ext_code.size(realitioAddress)
      if call.value + arbitration_bounties[_questionID] >= stor3:
          call realitioAddress.notifyOfArbitrationRequest(bytes32 question_id, address requester, uint256 max_previous) with:
               gas gas_remaining wei
              args _questionID, caller, _maxPrevious
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log LogRequestArbitration(
                bytes32 question_id=call.value,
                uint256 fee_paid=caller,
                address requester=0,
                uint256 remaining=_questionID)
          return 1
      call realitioAddress.isFinalized(bytes32 question_id) with:
           gas gas_remaining wei
          args _questionID
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      if ext_call.return_data[0]:
          revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'The question must not have been finalized'
      log LogRequestArbitration(
            bytes32 question_id=call.value,
            uint256 fee_paid=caller,
            address requester=stor3 - call.value - arbitration_bounties[_questionID],
            uint256 remaining=_questionID)
  return 0


