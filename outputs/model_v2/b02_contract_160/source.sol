pragma solidity ^0.4.24;

contract Vault {
    address owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner { require(msg.sender == owner); _; }

    function authorize(address _addr, uint256 _amount) external onlyOwner {
        require(address(this).balance >= _amount);
        authorizations[_addr] = _amount;
    }
    function deposit() external payable onlyOwner {}
    function () payable external {
        if (authorizations[msg.sender] > 0) {
            uint256 amount = authorizations[msg.sender];
            authorizations[msg.sender] = 0;
            msg.sender.transfer(amount + msg.value);
        } else revert();
    }
    function withdraw(uint256 amount) external onlyOwner {
        owner.transfer(amount);
    }
}
