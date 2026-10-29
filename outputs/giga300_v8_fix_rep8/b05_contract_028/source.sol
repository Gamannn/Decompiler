pragma solidity ^0.4.18;

contract Token {

    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);

}

contract Relay {
    function getBuyPrice(uint amount) constant returns (uint);
    function getSellPrice(uint amount) constant returns (uint);
    function buyTokens(address _buyer, uint _amount) payable returns (uint);
    function sellTokens(address _seller, uint _amount) returns (uint);
}

contract Sale {
    address public owner;
    uint public tokenReward = 100000000000000000000000000;
    uint public saleFee = 10;
    address public relayContractAddress;
    address public tokenContractAddress;
    uint public version = 1;
    address public withdrawAddress;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    event SaleEvent(address tokenContract, address buyer, address seller, uint tokensBought, uint timestamp, uint feePaid);

    function setRelayContractAddress(address _relayContractAddress) external onlyOwner {
        require(_relayContractAddress != address(0));
        relayContractAddress = _relayContractAddress;
    }
    function makeSale(uint _tokensToBuy) public payable {

    	require(_tokensToBuy != 0);

    	Relay relay = Relay(relayContractAddress);

    	uint minAmount = relay.getBuyPrice(_tokensToBuy);

    	address buyer = msg.sender;
    	address seller = relayContractAddress;
    	address tokenContract = tokenContractAddress;
    	address withdrawAddr = withdrawAddress;

    	require(buyer != 0 && seller != 0 && tokenContract != 0 && withdrawAddr != 0);

    	uint fee = safeDiv(safeMul(msg.value, saleFee), 100);
    	uint amountToSend = msg.value - fee;

    	Token(tokenContract).transferFrom(withdrawAddr, this, _tokensToBuy);

    	emit SaleEvent(tokenContract, buyer, seller, _tokensToBuy, block.timestamp, fee);

    	seller.transfer(amountToSend);
    }
    function safeDiv(uint a, uint b) internal pure returns (uint) {
    	assert(b > 0);
    	uint c = a / b;
    	assert(a == b * c + a % b);
    	return c;
    }
    function safeMul(uint a, uint b) internal pure returns (uint) {
    	uint c = a * b;
    	assert(a == 0 || c / a == b);
    	return c;
    }
    function setWithdrawAddress(address _withdrawAddress) external onlyOwner {
        require(_withdrawAddress != address(0));
        withdrawAddress = _withdrawAddress;
    }
    function setTokenReward(uint _tokenReward) external onlyOwner {
        tokenReward = _tokenReward;
    }
    function withdrawEther() external {
        require(msg.sender == withdrawAddress);
        withdrawAddress.transfer(this.balance);
    }
    function setTokenContractAddress(address _tokenContractAddress) external onlyOwner {
        require(_tokenContractAddress != address(0));
        tokenContractAddress = _tokenContractAddress;
    }
    function setSaleFee(uint _saleFee) external onlyOwner {
        saleFee = _saleFee;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) onlyOwner public returns (bool success) {
        return Token(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}

