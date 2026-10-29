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

contract ERC20 {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    string public name;
    string public symbol;
    uint256 public decimals;
    address public TRANSFER_PROXY;
    address public originalToken;
    mapping(address => bool) signers;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwnerOrProxy {
    	require(msg.sender == owner || msg.sender == TRANSFER_PROXY);
    	_;
    }

    function transferFrom(address _from, address _to, uint256 _value) public onlyOwnerOrProxy {
    	balances[_from] = balances[_from].add(_value);
    	balances[_to] = balances[_to].sub(_value);
    	emit Transfer(_from, _to, _value);
    }
    function balances(address _owner) public view returns (uint256) {
    	return balances[_owner];
    }
    function balanceOf(address _owner) public view returns (uint256) {
    	return balances[_owner];
    }
    function keccak(address _from, address _to, uint256 _value) public view returns (bytes32) {
    	return keccak256(_from, _to, _value);
    }
    function isValidSignature(
    	bytes32 hash,
    	uint8 v,
    	bytes32 r,
    	bytes32 s
    )
    	public
    	view
    	returns (bool)
    {
    	return signers[ecrecover(
    		keccak256("\x19Ethereum Signed Message:\n32", hash),
    		v,
    		r,
    		s
    	)];
    }
    function withdraw(
    	uint8 _v,
    	bytes32 _r,
    	bytes32 _s,
    	uint256 _amount,
    	uint256 _nonce
    ) public returns(bool) {
    	require(_nonce > now);

    	balances[msg.sender] = balances[msg.sender].sub(_amount);
    	msg.sender.transfer(_amount);
    	return true;
    }
    function transfer(address _to, uint256 _value) public constant returns (bool success) {
    	return false;
    }
    function depositLock(address _owner) public view returns (uint256) {
    	return balances[_owner];
    }
    function withdrawDifferentToken(address _tokenAddress, bool _toOriginalToken) public onlyOwner returns(bool success) {
    	require(_tokenAddress != address(0));
    	if (_toOriginalToken) {
    		require(ERC20(originalToken).transfer(signers[msg.sender], ERC20(_tokenAddress).balanceOf(this)));
    	} else {
    		require(ERC20(_tokenAddress).transfer(signers[msg.sender], ERC20(_tokenAddress).balanceOf(this)));
    	}
    	return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
    	if (_spender == TRANSFER_PROXY) {
    		return uint256(-1);
    	}
    	else {
    		return allowed[_owner][_spender];
    	}
    }
    function deposit(uint256 _value, uint256 _lockTime) public payable returns(bool success) {
    	require(_lockTime >= 1);

    	balances[msg.sender] = balances[msg.sender].add(msg.value);
    	lockTimes[msg.sender][_lockTime] = now + (_lockTime * 1 hours);
    	return true;
    }
    function addSigner(address _signer) external onlyOwner {
    	signers[_signer] = true;
    }
    function transferOwnership(address newOwner) public {
    	require(msg.sender == owner);
    	require(newOwner != address(0));
    	emit OwnershipTransferred(owner, newOwner);
    	owner = newOwner;
    }
}

