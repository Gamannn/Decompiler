pragma solidity ^0.4.18;

contract Ownable { }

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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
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

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract StandardToken is ERC20, BasicToken {

    mapping (address => mapping (address => uint256)) internal allowed;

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

    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }

    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

}

contract MintableToken is StandardToken, Ownable {
    event Mint(address indexed to, uint256 amount);
    event MintFinished();

    bool public mintingFinished = false;

    modifier canMint() {
        require(!mintingFinished);
        _;
    }

    function mint(address _to, uint256 _amount) onlyOwner canMint public returns (bool) {
        totalSupply_ = totalSupply_.add(_amount);
        balances[_to] = balances[_to].add(_amount);
        emit Mint(_to, _amount);
        emit Transfer(address(0), _to, _amount);
        return true;
    }

    function finishMinting() onlyOwner canMint public returns (bool) {
        mintingFinished = true;
        emit MintFinished();
        return true;
    }
}

contract OwnerManager {
    using SafeMath for uint256;
    MintableToken public token;
    uint256 public lifeTime;
    bool public mintingFinished;
    mapping(address => bool) public owners;
    mapping(address => uint32) public lastOwnersAction;
    uint256 public ownersCount;
    uint256 public needApprovesToConfirm;
    address[] private newOwners;
    AddOwnerRequest private currentAddOwnerRequest;
    RemoveOwnerRequest private currentRemoveOwnerRequest;
    NewMintRequest private currentNewMintRequest;
    FinishMintingRequest private currentFinishMintingRequest;
    struct AddOwnerRequest {
      address owner;
      uint256 time;
      bool confirmed;
      uint256 approves;
    }
    struct RemoveOwnerRequest {
      address owner;
      uint256 time;
      bool confirmed;
      uint256 approves;
    }
    struct NewMintRequest {
      address to;
      uint256 value;
      uint256 time;
      bool confirmed;
      uint256 approves;
    }
    struct FinishMintingRequest {
      uint256 time;
      bool confirmed;
      uint256 approves;
    }
    event AddOwnerRequestSetted(address indexed owner, uint256 time);
    event AddOwnerRequestApproved(address indexed owner, uint256 time);
    event AddOwnerRequestConfirmed(address indexed owner, uint256 time);
    event AddOwnerRequestCancelled(address indexed owner, uint256 time);
    event RemoveOwnerRequestSetted(address indexed owner, uint256 time);
    event RemoveOwnerRequestApproved(address indexed owner, uint256 time);
    event RemoveOwnerRequestConfirmed(address indexed owner, uint256 time);
    event RemoveOwnerRequestCancelled(address indexed owner, uint256 time);

    function owners(address addr) public view returns(bool) {
      return owners[addr];
    }
    function approveNewOwnersCount() external {
      require(owners[msg.sender]);
      require(newOwners.length > ownersCount);
      require(lastOwnersAction[currentAddOwnerRequest.owner] + lifeTime < now);

      for (uint i = 0; i < newOwners.length; i++) {
        require(currentAddOwnerRequest.owner != newOwners[i]);
      }

      currentAddOwnerRequest.confirmed = true;
      currentAddOwnerRequest.approves += 1;
      if (currentAddOwnerRequest.approves >= needApprovesToConfirm) {
        currentAddOwnerRequest.approves = 0;
        ownersCount = newOwners.length;
        for (i = 0; i < newOwners.length; i++) {
          owners[newOwners[i]] = true;
        }
        currentAddOwnerRequest.confirmed = false;
        emit AddOwnerRequestConfirmed(currentAddOwnerRequest.owner, now);
      }
    }
    function cancelAddOwnerRequest() external {
      require(msg.sender == currentAddOwnerRequest.owner);

      require(currentAddOwnerRequest.confirmed && !currentAddOwnerRequest.approves);

      currentAddOwnerRequest.confirmed = false;
      emit AddOwnerRequestCancelled(currentAddOwnerRequest.owner, now);
    }
    function addOwner() public view returns (address, uint256, bool, address, uint256, bool, uint256) {
      return (
        currentAddOwnerRequest.owner,
        currentAddOwnerRequest.time,
        currentAddOwnerRequest.confirmed,
        currentRemoveOwnerRequest.owner,
        currentRemoveOwnerRequest.time,
        currentRemoveOwnerRequest.confirmed,
        needApprovesToConfirm
      );
    }
    function cancelNewOwnersCountRequest() external {
      require(msg.sender == currentNewMintRequest.owner);

      require(currentNewMintRequest.confirmed || currentNewMintRequest.approves == 0);

      currentNewMintRequest.approves = 1;
      currentNewMintRequest.confirmed = false;

      emit NewMintRequestCancelled(currentNewMintRequest.to, currentNewMintRequest.time);
    }
    function cancelRemoveOwnerRequest() external {
      require(msg.sender == currentRemoveOwnerRequest.owner);

      require(currentRemoveOwnerRequest.confirmed || currentRemoveOwnerRequest.approves == 0);

      currentRemoveOwnerRequest.confirmed = true;

      emit RemoveOwnerRequestCancelled(currentRemoveOwnerRequest.owner, now);
    }
    function removeOwnerRequest2(address owner) external {
      require(owners[owner]);
      require(lastOwnersAction[owner] + lifeTime < now);

      lastOwnersAction[owner] = uint32(now);

      require(currentRemoveOwnerRequest.confirmed || currentRemoveOwnerRequest.approves == 0);
      require(currentRemoveOwnerRequest.confirmed || currentRemoveOwnerRequest.approves == 0);

      RemoveOwnerRequest memory request = RemoveOwnerRequest(owner, now, false, 0);
      currentRemoveOwnerRequest = request;

      emit RemoveOwnerRequestSetted(owner, now);
    }
    function ApproveFinishMintingRequest() external {
      require(owners[msg.sender]);
      require(currentFinishMintingRequest.confirmed && currentFinishMintingRequest.approves < needApprovesToConfirm);

      require(block.timestamp >= currentFinishMintingRequest.time + lifeTime);
      require(mintingFinished);

      for (uint i = 0; i < newOwners.length; i++) {
        require(newOwners[i] != msg.sender);
      }

      newOwners.push(msg.sender);
      currentFinishMintingRequest.approves += 1;

      if (currentFinishMintingRequest.approves >= needApprovesToConfirm) {
        token.finishMinting();
        currentFinishMintingRequest.confirmed = true;
        mintingFinished = true;
      }

      emit FinishMintingRequestConfirmed(msg.sender, currentFinishMintingRequest.approves);
    }
    function removeOwnerRequest(address owner) external {
      require(owners[msg.sender]);
      require(lastOwnersAction[owner] + lifeTime < now);

      lastOwnersAction[msg.sender] = uint32(now);

      require(currentRemoveOwnerRequest.confirmed || currentRemoveOwnerRequest.approves == 0);
      require(currentRemoveOwnerRequest2.confirmed || currentRemoveOwnerRequest2.approves == 0);

      currentRemoveOwnerRequest = RemoveOwnerRequest(owner, now, false, 0);
      currentRemoveOwnerRequest2 = RemoveOwnerRequest(owner, now, false, 0);

      removeOwners.push(owner);
      emit RemoveOwnerRequestSetted(owner, now);
    }
    function approveAddOwnerRequest() external {
      require(owners[msg.sender]);
      require(currentAddOwnerRequest.owner == address(0) && currentRemoveOwnerRequest.owner == address(0));

      require((currentAddOwnerRequest.time + lifeTime) < now);

      require(owners[currentAddOwnerRequest.owner]);
      currentAddOwnerRequest.approves += 1;
      newOwners.push(currentAddOwnerRequest.owner);
      if (needApprovesToConfirm >= currentAddOwnerRequest.approves) {
        currentAddOwnerRequest.confirmed = true;
        owners[currentAddOwnerRequest.owner] = true;
        ownersCount += 1;
        emit AddOwnerRequestConfirmed(currentAddOwnerRequest.owner, now);
      }
    }
    function removeOwners() public view returns (address[], bool[], bool[]) {
      return (newOwners, currentRemoveOwnerRequest.confirmed ? new bool[owners.length] : currentRemoveOwnerRequest.approves, currentRemoveOwnerRequest.confirmed ? new bool[owners.length] : currentRemoveOwnerRequest.approves);
    }
    function setNewOwnersCountToApprove(uint256 count) external {
      require(owners[msg.sender]);
      require(lastOwnersAction[msg.sender] + lifeTime < now);

      lastOwnersAction[msg.sender] = uint32(now);

      require(count > 1);
      currentNewMintRequest = NewMintRequest(
        msg.sender,
        count,
        now,
        false,
        0
      );
      newOwners.push(msg.sender);
      emit NewMintRequestSetted(msg.sender, count);
    }
    function lastOwnersAction(address _owner) public view returns (uint32) {
      return lastOwnersAction[_owner];
    }
    function cancelFinishMintingRequest() external {
      require(msg.sender == currentFinishMintingRequest.owner);
      require(currentFinishMintingRequest.confirmed);

      currentFinishMintingRequest.confirmed = false;
      emit FinishMintingRequestCancelled(currentFinishMintingRequest.owner, now);
    }
    function cancelRemoveOwnerRequest2() external {
      require(msg.sender == currentRemoveOwnerRequest.owner);

      require(currentRemoveOwnerRequest.confirmed && !currentRemoveOwnerRequest.approves);

      currentRemoveOwnerRequest.approves = 1;
      emit RemoveOwnerRequestCancelled(currentRemoveOwnerRequest.owner, now);
    }
    function approveRemoveOwnerRequest2() external {
      require(owners[msg.sender]);
      require(needApprovesToConfirm < ownersCount && ownersCount > 2);

      require(currentRemoveOwnerRequest.owner != address(0));
      require(currentRemoveOwnerRequest.confirmed == false);
      require(currentRemoveOwnerRequest.approves == 0);
      require(now >= currentRemoveOwnerRequest.time + lifeTime);

      uint256 i;
      for(i=0; i<currentRemoveOwnerRequest.approves; i++) {
        require(currentRemoveOwnerRequest.approvers[i] != msg.sender);
      }

      currentRemoveOwnerRequest.approves++;
      currentRemoveOwnerRequest.approvers[currentRemoveOwnerRequest.approves - 1] = msg.sender;

      if(currentRemoveOwnerRequest.approves >= needApprovesToConfirm) {
        currentRemoveOwnerRequest.confirmed = true;
        owners[currentRemoveOwnerRequest.owner] = false;
        ownersCount--;
        removeOwnerRequest(currentRemoveOwnerRequest.owner);
      }

      emit RemoveOwnerRequestConfirmed(currentRemoveOwnerRequest.owner, now);
    }
    function setNewMintRequest(address to, uint256 value) public {
      require(owners[msg.sender]);
      require(lastOwnersAction[msg.sender] + lifeTime < now);

      lastOwnersAction[msg.sender] = uint32(now);

      if (!(currentNewMintRequest.confirmed || currentNewMintRequest.approves == 0)) {
        delete currentNewMintRequest;
      }

      currentNewMintRequest = NewMintRequest(to, value, now, false, 0);
      newOwners.push(currentNewMintRequest.to);
      emit NewMintRequestSetted(to, value);
    }
    function cancelMintRequest() external {
      require(msg.sender == currentNewMintRequest.to);
      require(currentNewMintRequest.confirmed || !currentNewMintRequest.approves);

      currentNewMintRequest.time = now;
      currentNewMintRequest.confirmed = false;
      currentNewMintRequest.approves = 0;

      emit NewMintRequestCancelled(currentNewMintRequest.to, now);
    }
    function setNewApproves() public view returns (uint256, uint256, bool, address, bool, uint256) {
      return (
        currentNewMintRequest.approves,
        needApprovesToConfirm,
        currentNewMintRequest.confirmed,
        currentNewMintRequest.to,
        currentNewMintRequest.value > 0,
        currentNewMintRequest.time
      );
    }
    function finishMintingStruct() public view returns(bool, bool, address, uint256) {
      return (
        currentFinishMintingRequest.confirmed,
        currentFinishMintingRequest.approves < needApprovesToConfirm,
        currentFinishMintingRequest.owner,
        currentFinishMintingRequest.time
      );
    }
    function removeOwners2() public view returns (address, uint256, bool, address, uint256, bool, uint256) {
      return (
        currentRemoveOwnerRequest.owner,
        currentRemoveOwnerRequest.time,
        currentRemoveOwnerRequest.confirmed,
        currentRemoveOwnerRequest2.owner,
        currentRemoveOwnerRequest2.time,
        currentRemoveOwnerRequest2.confirmed,
        currentRemoveOwnerRequest2.approves
      );
    }
    function setNewMint() public view returns (address to, uint256 value, uint256 time, bool confirmed, uint256 approves) {
      to = currentNewMintRequest.to;
      value = currentNewMintRequest.value;
      time = currentNewMintRequest.time;
      confirmed = currentNewMintRequest.confirmed;
      approves = currentNewMintRequest.approves;
    }
    function approveRemoveOwnerRequest() external {
      require(owners[msg.sender]);
      require(needApprovesToConfirm < ownersCount && ownersCount > 2);

      require(currentRemoveOwnerRequest.confirmed == false);
      require(currentRemoveOwnerRequest.approves == 0 || currentRemoveOwnerRequest.approves == 1);
      require(now >= currentRemoveOwnerRequest.time + lifeTime);

      uint256 i;
      for(i=0; i<currentRemoveOwnerRequest.approves; i++) {
        require(currentRemoveOwnerRequest.approvers[i] != msg.sender);
      }

      currentRemoveOwnerRequest.approves++;
      currentRemoveOwnerRequest.approvers[currentRemoveOwnerRequest.approves - 1] = msg.sender;

      if(currentRemoveOwnerRequest.approves >= needApprovesToConfirm) {
        currentRemoveOwnerRequest.confirmed = true;
        owners[currentRemoveOwnerRequest.owner] = false;
        ownersCount--;
        removeOwnerRequest(currentRemoveOwnerRequest.owner);
      }

      emit RemoveOwnerRequestConfirmed(currentRemoveOwnerRequest.owner, now);
    }
    function setAddOwnerRequest(address owner) external {
      require(owners[msg.sender]);
      require(lastOwnersAction[owner] + lifeTime < now);

      lastOwnersAction[msg.sender] = uint32(now);
      if (!(currentAddOwnerRequest.time < now || currentAddOwnerRequest.confirmed || currentAddOwnerRequest.approves > 0)) {
        delete currentAddOwnerRequest;
      }
      currentAddOwnerRequest.owner = owner;
      currentAddOwnerRequest.time = now;
      currentAddOwnerRequest.confirmed = false;
      currentAddOwnerRequest.approves = 0;
      newOwners.push(owner);
      emit AddOwnerRequestSetted(owner, now);
    }
}


// dropped 2 malformed fragment(s) from the model output
