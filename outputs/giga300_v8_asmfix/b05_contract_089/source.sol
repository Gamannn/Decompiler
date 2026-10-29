pragma solidity ^0.4.11;

contract RealityCheck {
    address public owner;
    Realitio public realitio;
    mapping(bytes32 => uint256) public arbitration_bounties;
    uint256 dispute_fee;
    mapping(bytes32 => uint256) custom_dispute_fees;
    string public metadata;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyRealitio() {
        require(msg.sender == address(realitio));
        _;
    }

    function setDisputeFee(uint256 fee) external onlyOwner {
        dispute_fee = fee;
        DisputeFeeSet(fee);
    }
    function setCustomDisputeFee(bytes32 question_id, uint256 fee) external onlyOwner {
        custom_dispute_fees[question_id] = fee;
        CustomDisputeFeeSet(question_id, fee);
    }
    function setQuestionFee(uint256 fee) external onlyOwner {
        realitio.setCustomRequestCost(fee);
        QuestionFeeSet(fee);
    }
    function withdraw(address beneficiary) external onlyOwner {
        beneficiary.transfer(this.balance);
    }
    function setRealitio(Realitio _realitio) external onlyOwner {
        realitio = _realitio;
        RealitioAddressSet(_realitio);
    }
    function getDisputeFee(bytes32 question_id) constant returns (uint256) {
        if (custom_dispute_fees[question_id] > 0) return custom_dispute_fees[question_id];
        else return dispute_fee;
    }
    function requestArbitration(bytes32 question_id, uint256 deadline) payable returns(bool success){
        uint256 fee = getDisputeFee(question_id);

        require(fee > 0, "The arbitrator must have set a non-zero fee for the question");

        arbitration_bounties[question_id] += msg.value + fee;

        if(arbitration_bounties[question_id] >= fee){

            realitio.requestDispute(question_id, msg.sender, deadline);
            ArbitratorEvent(msg.value, msg.sender, 0);
            return true;
        } else {

            uint256 refund = fee - arbitration_bounties[question_id];
            ArbitratorEvent(refund, msg.sender, 1);
            return false;
        }

    }
    function ArbitratorEvent(uint256 value, address sender, uint8 status) private;
    function setMetaData(string meta_data) onlyOwner external {
        metadata = meta_data;
    }
    function callWithdraw() onlyOwner external {
        realitio.withdraw();
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function submitAnswerByArbitrator(bytes32 question_id, bytes32 answer, address arbitrator) external onlyOwner {
        delete arbitration_bounties[question_id];
        realitio.submitAnswerByArbitrator(question_id, answer, arbitrator);
    }
    function () payable {}
    function realitycheck() constant returns (address) {
        return address(realitio);
    }
}

