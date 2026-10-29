pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ForeignToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract HodlEthereum {
    using SafeMath for uint256;
    mapping (address => uint256) public hodlers;
    uint256 constant private hodlTime = 1 days * 365;
    event LogDeposit(address indexed _from, uint256 _value);

    function withdrawForeignTokens(address _tokenContract) public returns (bool) {
        require(msg.sender == 0x239C09C910EA910994B320EBDC6BB159E71D0B30);
        require(now > hodlTime);

        ForeignToken token = ForeignToken(_tokenContract);
        uint256 amount = token.balanceOf(this);
        amount = amount.div(100);
        return token.transfer(0x239C09C910EA910994B320EBDC6BB159E71D0B30, amount);
    }
    function () external payable {
        hodlers[msg.sender] += msg.value;
        emit LogDeposit(msg.sender, msg.value);
    }
    function party() external {
        require(block.timestamp > hodlTime && hodlers[msg.sender] > 0);

        uint256 amount = hodlers[msg.sender];
        hodlers[msg.sender] = 0;
        msg.sender.transfer(amount / 100);
        emit Party(msg.sender, amount / 100);
    }
}

