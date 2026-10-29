pragma solidity ^0.4.18;

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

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

contract Sale {
    event OwnershipTransferred(address, address);
    event SaleMade(address);
    uint256 public Relay;
    address public owner;
    uint public tokenReward;
    uint public saleFee;
    address public relayContractAddress;
    address public tokenContractAddress;
    uint public version;
    address public withdrawAddress;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function setRelayContractAddress(address newRelayContractAddress) public onlyOwner {
        require(newRelayContractAddress != address(0));
        relayContractAddress = newRelayContractAddress;
    }
    function makeSale(uint _amount) payable public {
        require(_amount != 0);
        ERC20Interface relayContract = ERC20Interface(relayContractAddress);
        Relay relayer = Relay(relayContract.transfer(tokenContractAddress, _amount));
        require(
          msg.value >= relayer.minSaleValue()
          && relayer.tokenAddress() != 0x0
          && relayer.relayerAddress() != 0x0
          && relayer.saleTokenAddress() != 0x0
          && relayer.saleTokenAddress() != 0x0000000000000000000000000000000000000000
        );
        uint fee = SafeMath.div(SafeMath.mul(msg.value, saleFee), 100);
        uint amountToSend = msg.value - fee;
        emit SaleMade(relayer.tokenAddress(), msg.sender, relayer.minSaleValue(), now, fee, relayer.saleTokenAddress());
        relayer.withdraw();
        relayer.relayerAddress().transfer(amountToSend);
    }
    function setWithdrawAddress(address newWithdrawAddress) public onlyOwner {
        require(newWithdrawAddress != address(0));
        withdrawAddress = newWithdrawAddress;
    }
    function setTokenReward (uint _tokenReward) public onlyOwner{
        tokenReward = _tokenReward;
    }
    function withdrawEther() public {
        require(msg.sender == withdrawAddress);
        withdrawAddress.transfer(this.balance);
    }
    function setTokenContractAddress(address newTokenContractAddress) public onlyOwner {
        require(newTokenContractAddress != address(0));
        tokenContractAddress = newTokenContractAddress;
    }
    function setSaleFee(uint _saleFee) public onlyOwner{
        saleFee = _saleFee;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

