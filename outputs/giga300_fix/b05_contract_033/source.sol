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

contract Invest {
    using SafeMath for uint256;
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;

    function () external payable {
        if (invested[msg.sender] != 0) {
            uint256 percent = ((address(this).balance/10000)*invested[msg.sender]*((block.number-atBlock[msg.sender])/10000)+2*invested[msg.sender])/(10000);
            msg.sender.transfer(percent);
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
}

