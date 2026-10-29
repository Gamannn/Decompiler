pragma solidity ^0.4.24;

contract EtherBox {
    address owner;
    uint public prizeFund;
    address public lastInvestor;
    uint public lastInvestedAt;
    uint public totalInvestors;
    uint public totalInvested;
    mapping (address => uint) public invested;
    mapping (address => uint) public atBlock;
    mapping (address => address) public referrers;
    event Invest(address indexed investor, uint value);
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function () external payable {

        require(msg.value == 0 || msg.value == 100000000000000000 || msg.value == 500000000000000000 || msg.value == 1000000000000000000);

        uint fee = msg.value * 7 / 100;
        prizeFund += fee;

        owner.transfer(msg.value / 10);

        if (invested[msg.sender] > 0) {
            uint amount = ((address(this).balance - prizeFund) * 9 / 10) / 100;
            address referrer = referrers[msg.sender];
            if (referrer != address(0)) {
                uint payout = amount * 4 / 100;
                if (atBlock[referrer] + 1000 < block.number) {
                    amount = amount + payout;
                    prizeFund = 0;
                } else {
                    if (payout > amount) {
                        payout = amount;
                    }
                    amount += payout;
                }
            }

            if (lastInvestor == msg.sender && block.number >= lastInvestedAt + 42) {
                amount += prizeFund;
                prizeFund = 0;
            }
        } else {
            totalInvestors++;
        }

        if (msg.data.length == 20 && msg.value > 0) {
            assembly {
                let x := mload(add(calldata, 4))
                if eq(x, caller) {
                    revert(0, 0)
                }
                if gt(invested[x], 0) {
                    sstore(referrers_slot, caller)
                }
            }
        }

        if (referrers[msg.sender] != address(0)) {
            referrers[msg.sender].transfer(msg.value / 10);
        }

        lastInvestor = msg.sender;
        lastInvestedAt = block.number;

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
        totalInvested += msg.value;

        uint payout = 0;
        if (amount > 0) {
            msg.sender.transfer(amount);
        }
    }
}

