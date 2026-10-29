pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract RealityCheck {
    using SafeMath for uint256;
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
    event DisputeFeeChanged(uint256 fee);
    event CustomDisputeFeeSet(bytes32 indexed question_id, uint256 bounty);
    event LogRequestArbitration(bytes32 indexed question_id, address requester, uint256 value);

    function setDisputeFee(uint256 fee) external onlyOwner {
        dispute_fee = fee;
        DisputeFeeChanged(fee);
    }
    function setCustomDisputeFee(bytes32 question_id, uint256 bounty) external onlyOwner {
        custom_dispute_fees[question_id] = bounty;
        CustomDisputeFeeSet(question_id, bounty);
    }
    function setQuestionFee(uint256 fee) external onlyOwner {
        realitio.setCost(fee);
    }
    function withdraw(address target) external onlyOwner {
        target.transfer(this.balance);
    }
    function setRealitio(address _realitio) external onlyOwner {
        realitio = Realitio(_realitio);
        emit OwnershipTransferred(owner, _realitio);
    }
    function getDisputeFee(bytes32 question_id) public view returns (uint256) {
        if(custom_dispute_fees[question_id] > 0){
            return custom_dispute_fees[question_id];
        }else{
            return dispute_fee;
        }
    }
    function requestArbitration(bytes32 question_id, uint256 bounty) external payable returns(bool success) {
        uint256 fee = getDisputeFee(question_id);

        require(fee > 0, "The arbitrator must have set a dispute fee for this question");

        arbitration_bounties[question_id] += msg.value + bounty;

        if(arbitration_bounties[question_id] >= fee){
            realitio.requestQuery(keccak256(question_id), metadata, 0, msg.sender);
            emit LogRequestArbitration(question_id, msg.sender, bounty);
            return true;
        } else {
            uint256 remaining = fee.sub(arbitration_bounties[question_id]);
            emit LogRequestArbitration(question_id, msg.sender, remaining);
            return false;
        }
    }
    function setMetaData(string meta_data) external onlyOwner {
        metadata = meta_data;
    }
    function callWithdraw() external onlyOwner {
        realitio.withdraw();
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function submitAnswerByArbitrator(bytes32 question_id, bytes32 answer_hash, address arbitrator) external onlyOwner {
        arbitration_bounties[question_id] = 0;
        realitio.submitAnswer(question_id, answer_hash, arbitrator);
    }
    function () payable public {}
    function realitycheck() public constant returns(Realitio){
        return realitio;
    }
}

