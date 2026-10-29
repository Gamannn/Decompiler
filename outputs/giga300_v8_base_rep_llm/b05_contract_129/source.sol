pragma solidity ^0.4.24;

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

contract St4ck {
    Block[][] public st4ckHeight;
    address public owner;
    mapping (address => uint256) public balance;
    bool public rowQuiter;
    struct Block {
        address buyer;
        uint256 price;
    }
    uint256 constant public st4ckCount = 100;
    uint256[st4ckCount] public price = [
        0.001 ether,
        0.002 ether,
        0.003 ether,
        0.004 ether,
        0.005 ether,
        0.006 ether,
        0.007 ether,
        0.008 ether,
        0.009 ether,
        0.01 ether,
        0.011 ether,
        0.012 ether,
        0.013 ether,
        0.014 ether,
        0.015 ether,
        0.016 ether,
        0.017 ether,
        0.018 ether,
        0.019 ether,
        0.02 ether,
        0.021 ether,
        0.022 ether,
        0.023 ether,
        0.024 ether,
        0.025 ether,
        0.026 ether,
        0.027 ether,
        0.028 ether,
        0.029 ether,
        0.03 ether,
        0.031 ether,
        0.032 ether,
        0.033 ether,
        0.034 ether,
        0.035 ether,
        0.036 ether,
        0.037 ether,
        0.038 ether,
        0.039 ether,
        0.04 ether,
        0.041 ether,
        0.042 ether,
        0.043 ether,
        0.044 ether,
        0.045 ether,
        0.046 ether,
        0.047 ether,
        0.048 ether,
        0.049 ether,
        0.05 ether,
        0.051 ether,
        0.052 ether,
        0.053 ether,
        0.054 ether,
        0.055 ether,
        0.056 ether,
        0.057 ether,
        0.058 ether,
        0.059 ether,
        0.06 ether,
        0.061 ether,
        0.062 ether,
        0.063 ether,
        0.064 ether,
        0.065 ether,
        0.066 ether,
        0.067 ether,
        0.068 ether,
        0.069 ether,
        0.07 ether,
        0.071 ether,
        0.072 ether,
        0.073 ether,
        0.074 ether,
        0.075 ether,
        0.076 ether,
        0.077 ether,
        0.078 ether,
        0.079 ether,
        0.08 ether,
        0.081 ether,
        0.082 ether,
        0.083 ether,
        0.084 ether,
        0.085 ether,
        0.086 ether,
        0.087 ether,
        0.088 ether,
        0.089 ether,
        0.09 ether,
        0.091 ether,
        0.092 ether,
        0.093 ether,
        0.094 ether,
        0.095 ether,
        0.096 ether,
        0.097 ether,
        0.098 ether,
        0.099 ether,
        0.1 ether
    ];
    event RowBought(
        uint256 indexed row,
        address indexed buyer,
        uint256 price
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function wereld(uint256 row, uint256 blockNumber) external view returns (address) {
        return st4ckHeight[row][blockNumber].buyer;
    }
    function buyBlock(uint256 row, uint256 blockNumber) external payable {
        balance[msg.sender] += msg.value;

        require(balance[msg.sender] >= price[row]);
        uint256 valueToSubtract = price[row];
        balance[msg.sender] -= valueToSubtract;

        if(row == st4ckHeight.length) {
            if(rowQuiter) revert();
            st4ckHeight.push();
        } else {
            require(st4ckHeight[row].length > blockNumber);
        }

        require(st4ckHeight[row][blockNumber].buyer != address(0));
        st4ckHeight[row][blockNumber].buyer = msg.sender;

        if(blockNumber == 0) {
            balance[owner] += valueToSubtract;
        } else {
            uint256 tip = SafeMath.div(SafeMath.mul(valueToSubtract, 99), 100);

            balance[st4ckHeight[row][blockNumber - 1].buyer] += tip;
            balance[owner] += SafeMath.div(valueToSubtract, 100);
        }
    }
    function withdraw() external {
        msg.sender.transfer(balance[msg.sender]);
        balance[msg.sender] = 0;
    }
    function setRowQuiter(bool r) public onlyOwner {
        rowQuiter = r;
    }
}

