pragma solidity ^0.4.18;

contract Payout {
    uint constant MAX_UINT = 2 ** 256 - 1;
    address owner;
    uint public getTargetAmount;
    uint public getPayment;
    uint public getFinalBlock;
    address public getMiner;
    uint public getTarget;
    event PayoutEvent(address indexed _miner, uint _amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function payout() external {

        if (block.number < getFinalBlock()) return;

        if (block.number >= getFinalBlock() + 11000) {
            owner.transfer((getBalance() / 2));
            getPayment /= 2;
            getTarget = MAX_UINT;
            getFinalBlock = block.number - 11000;
            getPayment = getBalance();
            return;
        }

        uint minerReward = getBalance() / 8;
        uint ownerReward = getBalance() / 40;
        getMiner.transfer(minerReward);

        owner.transfer(ownerReward);

        PayoutEvent(getMiner, minerReward);

        getPayment /= 40;
        getTarget = MAX_UINT;
        getFinalBlock = block.number - 11000;
        getPayment = getBalance();

    }
    function getBalance() internal constant returns (uint balance) {
        return this.balance - msg.value;
    }
    function () external payable {

        if (msg.sender != tx.origin) return;

        check();

        uint amount = getBalance();
        uint payment = getPayment;
        if (payment < getTargetAmount) return;

        uint minerReward = payment / 2;
        uint ownerReward = payment - minerReward;

        PayoutEvent(msg.sender, amount, payment);

        if (payment >= getTargetAmount && getTarget >= payment) {
            getMiner.transfer(minerReward);
            getPayment = payment;
            getFinalBlock = block.number + 10000;
            getTarget = MAX_UINT;
            PayoutEvent(getMiner, payment, getTarget, getFinalBlock);
        } else {
            uint fee = getBalance() / 40;
            ownerReward -= fee;
            ownerReward /= 2;
            ownerReward += fee;
            owner.transfer(ownerReward);
            ownerReward = payment - minerReward - ownerReward;
            ownerReward /= 2;
            ownerReward += fee;
            owner.transfer(ownerReward);
            PayoutEvent(owner, payment, getTarget, getFinalBlock);
        }
    }
    function check() internal {
        if (block.number >= getFinalBlock()) {
            payOut();
        }
    }
    function payOut() internal {
        if (getFinalBlock <= block.number + 10000) {
            getFinalBlock = block.number + 10000;
        }

        getTarget = getBalance() / 8;
        getPayment = 0;
        getFinalBlock = block.number;
        PayoutEvent(owner, getTarget, getFinalBlock);
    }
}

