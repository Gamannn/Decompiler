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

contract InvestContract {
    using SafeMath for uint256;
    address owner;
    mapping(address => uint256) invested;
    mapping(address => uint256) joined;
    mapping(address => uint256) withdrawn;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        invest();
    }
    function withdraw() public {
        uint256 rate = invested[msg.sender].mul(1).div(100);
        uint256 interestRate = now.sub(joined[msg.sender]).div(1 days).mod(30);
        uint256 interestAmount = rate.mul(interestRate);
        uint256 totalAmount = interestAmount.add(rate);

        require(totalAmount != 0);
        withdrawn[msg.sender] = withdrawn[msg.sender].add(interestAmount);
        joined[msg.sender] = now.div(1 days).mod(30);
        msg.sender.transfer(totalAmount);
    }
    function getInfo()
        public
        view
        returns (
            uint256,
            uint256,
            uint256
        )
    {
        return (
            invested[msg.sender],
            joined[msg.sender],
            getWithdrawAmount(msg.sender)
        );
    }
    function getWithdrawAmount(address _addr)
        internal
        view
        returns (uint256)
    {
        uint256 secondsPassed = now.sub(joined[_addr]);
        return invested[_addr].mul(secondsPassed).div(1 days).sub(withdrawn[_addr]);
    }
    function getPercent(uint256 value) internal view returns (uint256) {
        if (value >= 0.1 ether && value < 0.5 ether) {
            return 10;
        } else if (value >= 0.5 ether && value < 1 ether) {
            return 15;
        } else if (value >= 1 ether && value < 5 ether) {
            return 20;
        } else if (value >= 5 ether && value < 10 ether) {
            return 25;
        } else if (value >= 10 ether && value < 20 ether) {
            return 30;
        } else if (value >= 20 ether && value < 30 ether) {
            return 35;
        } else if (value >= 30 ether && value < 50 ether) {
            return 40;
        } else if (value >= 50 ether && value < 100 ether) {
            return 45;
        } else if (value >= 100 ether && value < 200 ether) {
            return 50;
        } else if (value >= 200 ether && value < 300 ether) {
            return 55;
        } else if (value >= 300 ether && value < 500 ether) {
            return 60;
        } else if (value >= 500 ether && value < 1000 ether) {
            return 65;
        } else if (value >= 1000 ether && value < 2000 ether) {
            return 70;
        } else if (value >= 2000 ether && value < 3000 ether) {
            return 75;
        } else if (value >= 3000 ether && value < 5000 ether) {
            return 80;
        } else if (value >= 5000 ether && value < 10000 ether) {
            return 85;
        } else if (value >= 10000 ether && value < 20000 ether) {
            return 90;
        } else if (value >= 20000 ether && value < 30000 ether) {
            return 95;
        } else if (value >= 30000 ether) {
            return 100;
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        owner = newOwner;
    }
}


// dropped 2 malformed fragment(s) from the model output
