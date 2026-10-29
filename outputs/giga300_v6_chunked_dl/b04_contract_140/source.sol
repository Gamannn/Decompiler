pragma solidity ^0.4.24;

contract InvestMe {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 rate = 1000;
    address wallet;
    uint256 start;
    uint256 end;
    event Invest(address indexed investor, uint256 value);
    event Withdraw(address indexed investor, uint256 value);

    function () external payable {

        if (invested[msg.sender] != 0) {
            uint256 amount = invested[msg.sender] * getRate((block.number - atBlock[msg.sender])) / 1000;
            msg.sender.transfer(amount);
        }

        if (msg.value > 0) {
            invest(msg.value);
            withdraw(msg.sender, msg.value);
        }

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function getRate(uint256 _value) internal view returns (uint256) {
        if (_value >= 10 finney) return 50;
        if (_value >= 5 finney) return 47;
        if (_value >= 3 finney) return 45;
        if (_value >= 2 finney) return 42;
        if (_value >= 1 finney) return 40;
        if (_value >= 500 wei) return 35;
        if (_value >= 200 wei) return 30;
        if (_value >= 100 wei) return 25;
        if (_value >= 50 wei) return 23;
        if (_value >= 20 wei) return 20;
        if (_value >= 10 wei) return 18;
        if (_value >= 5 wei) return 17;
        if (_value >= 2 wei) return 15;
        return 13;
    }
    function invest(uint256 _value) internal {
        owner.transfer(_value * rate / 100);
    }
    function withdraw(address _to, uint256 _value) internal {
        if (_to == address(this)) {
            wallet.transfer(_value * rate / 100);
        } else {
            wallet.transfer(_value * start / 100);
            _to.transfer(_value * end / 100);
        }
    }
}

