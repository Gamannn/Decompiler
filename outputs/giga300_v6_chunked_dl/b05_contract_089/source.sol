pragma solidity ^0.4.18;

contract RealityCheck {
    address public owner;
    Realitio public realitio;
    mapping(bytes32 => uint256) public arbitration_bounties;
    uint256 dispute_fee = 0.001 ether;
    mapping(bytes32 => uint256) custom_dispute_fees;
    string public metadata;
    address constant realitycheck = 0x0000000000000000000000000000000000000001;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event SetRealitioEvent(Realitio indexed new_realitio);
    event RequestArbitrationEvent(uint256 value, address sender, uint256 remaining);

    function setDisputeFee(uint256 fee_in_wei) public onlyOwner {
        dispute_fee = fee_in_wei;
        emit DisputeFeeChanged(fee_in_wei);
    }
    function setCustomDisputeFee(bytes32 question_id, uint256 fee_in_wei) public onlyOwner {
        custom_dispute_fees[question_id] = fee_in_wei;
        emit CustomDisputeFeeSet(question_id, fee_in_wei);
    }
    function setQuestionFee(uint256 fee_in_wei) public onlyOwner {
        realitio.setQuestionFee(fee_in_wei);
        emit QuestionFeeChanged(fee_in_wei);
    }
    function withdraw(address beneficiary) public onlyOwner {
        _withdraw(beneficiary);
    }
    function _withdraw(address beneficiary) internal {
        beneficiary.transfer(this.balance);
    }
    function setRealitio(Realitio _realitio) external onlyOwner {
        realitio = _realitio;
        emit SetRealitioEvent(realitio);
    }
    function getDisputeFee(bytes32 question_id) public view returns (uint256 fee) {
        if (custom_dispute_fees[question_id] > 0) {
            return dispute_fee;
        } else {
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
    function transferOwnership(address new_owner) external onlyOwner {
        owner = new_owner;
    }
}

