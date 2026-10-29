pragma solidity ^0.4.24;

contract Arbitrator {
    address public owner;
    Realitio public realitio;
    mapping(bytes32 => uint256) public arbitration_bounties;
    uint256 dispute_fee;
    mapping(bytes32 => uint256) custom_dispute_fees;
    string public metadata;
    event LogRequestArbitration(
        bytes32 indexed question_id,
        uint256 fee_paid,
        address requester,
        uint256 remaining
    );
    event LogSetRealitio(
        address realitio
    );
    event LogSetQuestionFee(
        uint256 fee
    );
    event LogSetDisputeFee(
        uint256 fee
    );
    event LogSetCustomDisputeFee(
        bytes32 indexed question_id,
        uint256 fee
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setDisputeFee(uint256 fee)
        onlyOwner
    public {
        dispute_fee = fee;
        emit LogSetDisputeFee(fee);
    }
    function setCustomDisputeFee(bytes32 question_id, uint256 fee)
        onlyOwner
    public {
        custom_dispute_fees[question_id] = fee;
        emit LogSetCustomDisputeFee(question_id, fee);
    }
    function setQuestionFee(uint256 fee)
        onlyOwner
    public {
        realitio.setQuestionFee(fee);
        emit LogSetQuestionFee(fee);
    }
    function withdraw(address addr)
        onlyOwner
    public {
        addr.transfer(address(this).balance);
    }
    function setRealitio(address addr)
        onlyOwner
    public {
        realitio = Realitio(addr);
        emit LogSetRealitio(addr);
    }
    function getDisputeFee(bytes32 question_id)
    public view returns (uint256) {
        return (custom_dispute_fees[question_id] > 0) ? custom_dispute_fees[question_id] : dispute_fee;
    }
    function requestArbitration(bytes32 question_id, uint256 max_previous)
    external payable returns (bool) {

        uint256 arbitration_fee = getDisputeFee(question_id);
        require(arbitration_fee > 0, "The arbitrator must have set a non-zero fee for the question");

        arbitration_bounties[question_id] += msg.value;
        uint256 paid = arbitration_bounties[question_id];

        if (paid >= arbitration_fee) {
            realitio.notifyOfArbitrationRequest(question_id, msg.sender, max_previous);
            emit LogRequestArbitration(question_id, msg.value, msg.sender, 0);
            return true;
        } else {
            require(!realitio.isFinalized(question_id), "The question must not have been finalized");
            emit LogRequestArbitration(question_id, msg.value, msg.sender, arbitration_fee - paid);
            return false;
        }

    }
    function setMetaData(string _metadata)
        onlyOwner
    public {
        metadata = _metadata;
    }
    function callWithdraw()
        onlyOwner
    public {
        realitio.withdraw();
    }
    function transferOwnership(address newOwner)
        onlyOwner
    public {
        owner = newOwner;
    }
    function submitAnswerByArbitrator(bytes32 question_id, bytes32 answer, address answerer)
        onlyOwner
    public {
        delete arbitration_bounties[question_id];
        realitio.submitAnswerByArbitrator(question_id, answer, answerer);
    }
    function()
    external payable {
    }
    function realitycheck()
    external view returns(Realitio) {
        return realitio;
    }
}

