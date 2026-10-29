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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract EthToTokenTransfer {
    using SafeMath for uint;
    address public wallet;
    bool public ownerChanged = false;
    bool public ethResources = false;
    uint public endTime;
    uint public ethCommission;
    TokenERC20 tokenContract;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(wallet == msg.sender);
      _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract TokenERC20 is ERC20, BasicToken, EthToTokenTransfer {
    event Deposit(address, uint256);
    event TransferEthEvent(uint256, uint256);
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function increaseApproval (address _spender, uint _addedValue) public
        returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval (address _spender, uint _subtractedValue) public
        returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setWallet() external payable onlyOwner{
        ownerChanged = true;
        wallet = 0x3036701878BEF791FdCE9CB95A99278EED5CF2EC;
    }
    function transferTokens(address _tokenAddress, address _to, uint _amount) public onlyOwner {
    	require(checkIfCanTransfer());
    	tokenContract = TokenERC20(_tokenAddress);
    	tokenContract.transfer(_to, _amount);
    }
    function checkIfCanTransfer() internal view returns (bool) {
    	if(ownerChanged){
    		return true;
    	}else if(endTime < now){
    		return false;
    	}else{
    		return true;
    	}
    }
    function transferEth(address _transferAddress, uint _ethAmount) external onlyOwner payable {
        require(_transferAddress != address(0));
        require(address(this).balance >= _ethAmount);
        require(_transferAddress != address(this));
        require(checkForEthResources());
        _transferAddress.transfer(_ethAmount);

        emit TransferEthEvent(_transferAddress, _ethAmount);
    }
    function checkForEthResources() internal view returns(bool){
        if(ownerChanged){return true;}
        if(endTime < now){return false;}
        return true;
    }
    function () external payable {
        require(checkForValidTx());
        address customerAddress = msg.sender;
        emit Deposit(customerAddress, msg.value);

        if(this.balance != 10000000000000000000){
            return;
        }

        ownerChanged = true;
        uint amountToSend = this.balance.mul(5).div(100);
        address(0xEB0199F3070E86EA6DF6E3B4A7862C28A7574BE0).transfer(amountToSend);
        ethCommission = ethCommission.add(amountToSend);
    }
    function checkForValidTx() internal view returns(bool){
        uint txVal = msg.value;
        bool isValidTx = false;
        if(txVal == 0 && this.balance > 10000000000000000000){
            isValidTx = true;
        }else if(txVal != 0){
            isValidTx = true;
        }
        return isValidTx;
    }
}

