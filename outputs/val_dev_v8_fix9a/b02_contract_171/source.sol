pragma solidity ^0.5.1;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        require(c >= a);
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        require(c / a == b);
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b > 0);
        c = a / b;
    }
}

interface OracleInterface {
	function getLatestPrice () external view returns (
		uint256 price,
		uint256 roundID,
		uint256 startedAt,
		uint256 reportedAt,
		uint256 answeredInRound
	);

	function getTimestamp () external view returns (
		uint256 timestamp,
		uint256 roundID,
		uint256 startedAt,
		uint256 reportedAt,
		uint256 answeredInRound
	);
}

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public symbol;
    string public  name;
    uint8 public decimals;
    uint public totalSupply;
    uint public getPEG;
    uint public getOraclePriceETH_USD;
    uint public getNextPriceAdjustmentTime;
    mapping(address => uint) public balanceOf;
    mapping(address => mapping(address => uint)) public allowance;
    address private oracleAddress;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
    	getEther( msg.value );
    }
    function approve(address spender, uint tokens) public returns (bool success) {
    	allowance[msg.sender][spender] = tokens;
    	emit Approval(msg.sender, spender, tokens);
    	return true;
    }
    function dumpContractCode() external view returns(bytes memory) {
        return assembly {
          let size := extcodesize(address)
          let ptr := mload(0x40)
          mstore(ptr, size)
          mstore(add(ptr, 0x20), extcodecopy(address, 0, 0, size, ptr+0x20, size))
          mstore(0x40, add(add(ptr, size), 0x20))
          mreturn(add(ptr, 0x1))
        }
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success) {
        require(to != address(0) && to != address(this));
        balanceOf[from] = balanceOf[from].sub(tokens);
        allowance[from][msg.sender] = allowance[from][msg.sender].sub(tokens);
        balanceOf[to] = balanceOf[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function burn(uint256 tokens) public returns (bool success) {
        totalSupply = totalSupply.sub(tokens);
        balanceOf[msg.sender] -= tokens;
        emit Transfer(msg.sender, address(0), tokens);
        return true;
    }
    function getPoolBalances() public view returns (uint etherPoolBalance, uint pegPoolBalance) {
        etherPoolBalance = address(this).balance;
        pegPoolBalance = balanceOf[address(this)];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address to, uint tokens) public returns (bool success) {
        require(to != address(0));
        if (to == address(this)) {
            return burn(tokens);
        } else {
            balanceOf[msg.sender] = balanceOf[msg.sender].sub(tokens);
            balanceOf[to] = balanceOf[to].add(tokens);
            emit Transfer(msg.sender, to, tokens);
            return true;
        }
    }
    function inflateEtherPool() public returns(bool success){
        return true;
    }
    function approveAndCall(address spender, uint tokens, bytes memory data) public returns (bool success) {
        allowance[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        require(tokenAddress != address(this));
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function getEther(uint amount) public returns (bool success, uint etherValue) {
      etherValue = amount.mul(balanceOf[address(this)]).div(totalSupply);

      etherValue = etherValue.mul(10**18).div(getPEG);

      etherValue = address(this).balance.mul(etherValue).div(10**18);

      balanceOf[address(this)] = balanceOf[address(this)].add(amount);
      balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);

      emit Transfer(address(this), msg.sender, amount);
      emit Transfer(address(this), msg.sender, amount);

      msg.sender.transfer(etherValue);

      if (now < getNextPriceAdjustmentTime.add(getPEG)) {
        getPrice();
      }

      return (true, etherValue);
    }
    function getPrice() private {
      OracleInterface oracleInstance = OracleInterface(oracleAddress);
      uint price;
      (price,,,) = oracleInstance.getLatestPrice();

      uint ethPrice = price.div(10**8);

      uint nextPriceAdjustmentTime = now.add(1 hours);

      uint peg = ethPrice.mul(10**18).div(price.mul(10**8));

      uint minPEG = 10**18;
      uint maxPEG = 10**20;

      if (peg < minPEG) {
        peg = minPEG;
      } else if (peg > maxPEG) {
        peg = maxPEG;
      }

      getPEG = peg;
      getNextPriceAdjustmentTime = nextPriceAdjustmentTime;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

