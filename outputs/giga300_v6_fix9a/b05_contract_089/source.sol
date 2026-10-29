pragma solidity ^0.4.18;

contract RealityCheck {
    address public owner;
    realitio public realitio;
    mapping(bytes32 => uint256) public arbitration_bounties;
    uint256 dispute_fee = 0.001 ether;
    mapping(bytes32 => uint256) custom_dispute_fees;
    string public metadata;
    address constant realitycheck_ = 0x0000000000000000000000000000000000000001;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event DisputeFeeChanged(uint256 new_fee);
    event CustomDisputeFeeSet(bytes32 indexed question_id, uint256 fee);
    event QuestionFeeSet(uint256 fee_in_wei);
    event SetRealitioEvent(Realitio indexed new_realitio);
    event RequestArbitrationEvent(uint256 value, address sender, uint256 remaining);

    function setDisputeFee(uint256 fee_in_wei) public onlyOwner{
        dispute_fee = fee_in_wei;
        emit DisputeFeeChanged(fee_in_wei);
    }
    function setCustomDisputeFee(bytes32 question_id, uint256 fee) public onlyOwner {
        custom_dispute_fees[question_id] = fee;
        CustomDisputeFeeSet(question_id, fee);
    }
    function setQuestionFee(uint256 fee_in_wei) public onlyOwner {
        realitio.setCost(fee_in_wei);
        emit QuestionFeeSet(fee_in_wei);
    }
    function withdraw(address target) external onlyOwner {
        target.transfer(this.balance);
    }
    function setRealitio(Realitio _realitio) public onlyOwner {
        realitio = _realitio;
        emit SetRealitioEvent(realitio);
    }
    function getDisputeFee(bytes32 question_id) public view returns (uint256 fee) {
    	if (custom_dispute_fees[question_id] > 0) {
    		return dispute_fee;
    	}
    	else {
    		return custom_dispute_fees[question_id];
    	}
    }
    function requestArbitration(bytes32 question_id, uint256 bounty) external payable returns(bool success){
        uint256 fee = getDisputeFee(question_id);

        if(fee <= 0) revert("The arbitrator must have set a non-zero fee for the question");

        arbitration_bounties[question_id] += msg.value + fee;

        if(arbitration_bounties[question_id] >= fee){

            realitio.requestDispute(question_id, msg.sender, 0);

            emit RequestArbitrationEvent(msg.value, msg.sender, 0);

            return true;
        } else {

            uint256 remaining = fee - arbitration_bounties[question_id];

            if(realitio.hasAnswer(question_id)) revert("The question must not have been finalized");

            emit RequestArbitrationEvent(msg.value, msg.sender, remaining);

            return false;
        }

    }
    function setMetaData(string meta_data) public onlyOwner {
    	metadata = meta_data;
    }
    function callWithdraw() external onlyOwner {
        realitio.withdraw();
    }
    function transferOwnership(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function submitAnswerByArbitrator(bytes32 question_id, bytes32 answer_hash, address arbitrator) external onlyOwner {
        arbitration_bounties[question_id] = 0;
        realitio.submitAnswerByArbitrator(question_id, answer_hash, arbitrator);
    }
    function () payable {}
    function realitycheck() external view returns(address) {
    	return realitycheck_;
    }
}

