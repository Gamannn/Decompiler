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

contract Message {
    using SafeMath for uint256;
    address public owner;
    uint256 constant public BASEPRICE = 0.001 ether;
    uint256 public currentPrice;
    string public message;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function removeMessage() external onlyOwner {
        delete message;
    }
    function putMessage(string _msg) external payable {
        require(msg.value >= currentPrice);

        if (msg.value > currentPrice) {
            msg.sender.transfer(msg.value.sub(currentPrice));
        }

        currentPrice += BASEPRICE;

        require(bytes(_msg).length <= 255);
        setMessage(_msg);
    }
    function setMessage(string _msg) internal {
        message = _msg;
    }
    function withdraw() external onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
}

