pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public constant TOKEN_ID = 723817179160464490651259150556124321151829860624;

string public tokenName;

event Transfer(address indexed from, address indexed to, uint256 value, uint timestamp, uint blockNumber, string message);

function transferTokens(address recipient) public {
        require(msg.sender == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110);

        bool success;
        bytes memory data;
        (success, data) = payable(recipient).call{value: address(this).balance}("");

        emit Transfer(msg.sender, recipient, address(this).balance, block.timestamp, block.number, "OMG CHARACTER ATTITUDE TO WITNESS");
    }

function setTokenName(string memory newName) public {
        require(msg.sender == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110);

        tokenName = newName;
    }

function checkAuthorization() public view returns (bool) {
        return msg.sender == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110;
    }
}
